"""Validate the native racks and build a portable, reproducible release ZIP."""
from __future__ import annotations

import gzip
import hashlib
import json
from pathlib import Path
import xml.etree.ElementTree as ET
import zipfile


ROOT = Path(__file__).resolve().parents[1]
ALLOWED_DEVICES = {
    "AudioEffectGroupDevice", "AudioBranchMixerDevice", "StereoGain", "Eq8",
    "Reverb", "Delay", "Saturator", "Vocoder", "PhaserNew",
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def value(node: ET.Element, path: str) -> str:
    child = node.find(path)
    require(child is not None, f"Missing {path}")
    return child.attrib["Value"]


def validate(entry: dict) -> Path:
    filename = entry["file"]
    require(Path(filename).name == filename, "Preset path must be a filename")
    path = ROOT / "presets" / filename
    data = path.read_bytes()
    require(hashlib.sha256(data).hexdigest() == entry["sha256"], f"Hash mismatch: {filename}")
    root = ET.fromstring(gzip.decompress(data))
    outer = root.find("GroupDevicePreset")
    require(outer is not None, f"Missing rack: {filename}")
    device = outer.find("Device")[0]
    require(value(device, "UserName") == entry["rack_name"], f"Wrong rack name: {filename}")
    require(value(device, "NumVisibleMacroControls") == "2", f"Expected two macros: {filename}")
    for index, name in enumerate(("Intensity", "Dry / Wet")):
        require(value(device, f"MacroDisplayNames.{index}") == name, f"Wrong macro: {filename}")
        require(float(value(device, f"MacroControls.{index}/Manual")) == (64, 127)[index],
                f"Wrong macro default: {filename}")

    classes = {d[0].tag for d in root.iter("Device") if len(d)}
    require(classes <= ALLOWED_DEVICES, f"Non-native device: {filename}")
    require(classes == set(entry["native_device_types"]), f"Device manifest mismatch: {filename}")
    for tag in ("DevicePresets", "BranchPresets", "ReturnBranchPresets"):
        for node in root.iter(tag):
            ids = [child.get("Id") for child in node]
            require(len(ids) == len(set(ids)), f"Duplicate {tag} IDs: {filename}")
    for tag, wet_path in (("Delay", "DryWet/Manual"), ("Reverb", "MixDirect/Manual"),
                          ("Vocoder", "DryWet/Manual")):
        for processor in root.iter(tag):
            require(float(value(processor, wet_path)) == 1, f"Internal dry leak: {filename}")

    found_mix = False
    for rack in root.iter("GroupDevicePreset"):
        branches = list(rack.find("BranchPresets"))
        original = [b for b in branches if value(b, "Name").startswith("ORIGINAL -")]
        wet = [b for b in branches if value(b, "Name").startswith("WET -")]
        if not original or not wet:
            continue
        require(len(original) == len(wet) == 1, f"Ambiguous dry/wet routing: {filename}")
        require(float(value(original[0], "BranchSelectorRange/Max")) == 126,
                f"Original branch not excluded at 127: {filename}")
        require(float(value(wet[0], "BranchSelectorRange/Max")) == 127,
                f"Wet branch missing at 127: {filename}")
        mix_device = rack.find("Device")[0]
        selector = mix_device.find("ChainSelector")
        require(value(selector, "KeyMidi/Channel") == "16" and
                value(selector, "KeyMidi/NoteOrController") == "1",
                f"Dry/wet macro is not mapped to selector: {filename}")
        require(float(value(selector, "Manual")) == 127, f"Wrong selector default: {filename}")
        require(float(value(selector, "MidiControllerRange/Min")) == 0 and
                float(value(selector, "MidiControllerRange/Max")) == 127,
                f"Wrong selector macro range: {filename}")
        found_mix = True
    require(found_mix, f"Missing dry/wet routing: {filename}")

    for node in root.iter():
        for text in node.attrib.values():
            require(not (":\\" in text or "/Users/" in text or "OneDrive" in text),
                    f"Local path in preset: {filename}")
    return path


def main() -> None:
    manifest_path = ROOT / "presets" / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    entries = manifest["presets"]
    require(manifest["name"] == "Friendless Dials", "Wrong collection name")
    require(len(entries) == 7 and len({e["file"] for e in entries}) == 7, "Expected seven unique racks")
    paths = [validate(entry) for entry in entries]
    require({p.name for p in paths} == {p.name for p in (ROOT / "presets").glob("*.adg")},
            "Unexpected preset files")
    output = ROOT / "dist"
    output.mkdir(exist_ok=True)
    archive = output / f"Friendless-Dials-v{manifest['version']}.zip"
    files = [(path, f"Friendless Dials/{path.name}") for path in paths]
    files += [(manifest_path, "Friendless Dials/manifest.json")]
    files += [
        (ROOT / name, name)
        for name in ("README.md", "LICENSE", "CHANGELOG.md", "assets/friendless-dials.webp")
    ]
    with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for path, name in sorted(files, key=lambda item: item[1]):
            info = zipfile.ZipInfo(name, date_time=(2026, 12, 2, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            z.writestr(info, path.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    with zipfile.ZipFile(archive) as z:
        require(z.testzip() is None, "Corrupt ZIP member")
        for path, name in files:
            require(z.read(name) == path.read_bytes(), f"ZIP content mismatch: {name}")
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    (output / "SHA256SUMS.txt").write_text(f"{digest}  {archive.name}\n", encoding="utf-8")
    print(f"Validated {len(paths)} native racks")
    print(f"Release: {archive}")
    print(f"SHA-256: {digest}")


if __name__ == "__main__":
    main()
