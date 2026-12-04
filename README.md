# Friendless Dials

**Seven free Ableton Live racks for making whatever comes next sound like a bad idea.**

**[Download the ZIP](https://github.com/btesser/friendless-dials/releases/download/v1.0.0/Friendless-Dials-v1.0.0.zip)** · [Quick start](#quick-start) · [Pick a rack](#pick-a-rack) · [Release notes](https://github.com/btesser/friendless-dials/releases/latest)

[![Friendless Dials build-up racks for Ableton Live, with two knobs lit in orange](assets/friendless-dials.webp)](https://github.com/btesser/friendless-dials/releases/latest)

Automate **Intensity** into a drop, then use **Dry / Wet** to blend the effect on a track or run it fully wet on a Return. The seven racks cover everything from a long reverb swell to tempo-locked echoes, rising noise, and phaser sweeps. They use **only stock Ableton effects** and require zero third-party VSTs, Max devices, or external samples.

## Quick start

1. Download and unzip [Friendless Dials](https://github.com/btesser/friendless-dials/releases/download/v1.0.0/Friendless-Dials-v1.0.0.zip).
2. Copy the unpacked `Friendless Dials` folder into your Ableton User Library at `Presets/Audio Effects/Audio Effect Rack`.
3. Drag a rack from Live’s browser onto a track or Return track. Start with **Intensity** at **0**, then automate it up over a few bars.

**Compatibility.** All seven racks were loaded and checked in **Live 12.4.25b2**. Earlier versions are unverified. Your Live edition needs the devices in your chosen rack, which may include Utility, EQ Eight, Reverb, Delay, Saturator, Vocoder, and Phaser-Flanger.

## Two dials

| Macro | What it does |
| --- | --- |
| **Intensity** | Sweeps the build-up from 0 to 127, moving filters, chain levels, and effects together. The most extreme settings are at the top of the range. |
| **Dry / Wet** | Crossfades from the shaped original signal at 0 to effects only at 127. Defaults to 127. |

**On a Return track**, leave **Dry / Wet at 127** and use the track’s Send control to feed the rack. Only the effect layers come back through the Return. At **Intensity 0**, those layers are muted.

**On a track**, turn down **Dry / Wet** to blend in the original branch. That branch still follows the rack’s filter and gain shaping as you turn up **Intensity**. For a fully clean comparison, switch the rack off.

## Pick a rack

| Rack | What you’ll hear |
| --- | --- |
| **Twist in the Air** | A filtered signal and a long reverb bloom. |
| **Helium Bumping** | Eighth-note echoes that wash out into reverb. |
| **Glow Limit** | A reverb swell with saturation on the wet path. |
| **Bass Melting Joy** | Eighth- and sixteenth-note echoes with separate reverb blooms. |
| **Snack in the Bass** | Reverb, input-following noise, and a rising phaser synced to Live’s tempo. |
| **Broken Beats** | Both delay rates, input-following noise, and a tempo-synced rising phaser. |
| **Ta-Da Dynamite** | Reverb, both delay rates, noise, and a phaser sweep you drive with Intensity. |

The delays follow Live’s tempo. The noise layers use Vocoder’s internal noise carrier and follow the incoming audio. The tempo-synced phasers rise over eight bars.

## Sound and performance

These are stock-device interpretations of build-up effects. The filter states still crossfade between rack chains. The v1.1.0 source build uses fewer processing devices by moving eligible fixed gains to the rack's chain mixers and pruning redundant filter snapshots.

All seven optimized racks imported individually into Live 12 Suite 12.4.16 and were compared with v1.0.0 as inserts and as fully wet Return tracks. The largest measured RMS difference during an Intensity ramp was 0.132 dB on the test fixture.

On four-track fixtures on one laptop, Live's median playback CPU readings moved from 3% to 2% for Twist in the Air and from 16% to 15% for Ta-Da Dynamite, with overlapping ranges in both comparisons. In a separate follow-up on the same laptop, matched Live sets opened about 19–20% faster on warm runs.

## Validate and package

The editable `.adg` files and the [preset manifest](presets/manifest.json) live in `presets/`. Build the ZIP and SHA-256 checksums with Python’s standard library.

```sh
python scripts/package.py
```

The outputs are `dist/Friendless-Dials-v1.1.0.zip` and `dist/SHA256SUMS.txt`. The validator checks device types, macro defaults, preset IDs, and full-wet routing.

## License

The rack arrangements, documentation, and packaging code are available under the [MIT License](LICENSE). Ableton Live and its devices are subject to Ableton’s terms. Friendless Dials is an independent project.
