# Friendless Dials

Seven native Ableton Live Audio Effect Racks for build-ups, washes, rhythmic echoes, noise lifts, and rising phase sweeps. Two dials. Questionable company.

**[Download the latest release](https://github.com/btesser/friendless-dials/releases/latest)**

## Install

1. Download and unzip `Friendless-Dials-v1.0.0.zip` from Releases.
2. Copy the `Friendless Dials` folder into your Ableton User Library under `Presets/Audio Effects/Audio Effect Rack`.
3. Drag a rack from Live's browser onto an audio track or Return track.

Built and loaded successfully in **Live 12.4.25b2**. Older Live versions have not been verified. Your Live edition must include every device used by the selected rack: Utility, EQ Eight, Reverb, Delay, Saturator, Vocoder, and Phaser-Flanger as applicable. No third-party plugins, Max devices, or external samples are required.

## The dials

| Macro | What it does |
| --- | --- |
| **Intensity** | Moves the build-up from 0 to 127, shaping filters, path levels, and the preset's effect layers together. The final part of the range pushes into the most extreme settings. |
| **Dry / Wet** | Crossfades from the shaped original branch at 0 to effects only at 127. Defaults to 127. |

**For sends:** put the rack on a Return track and leave **Dry / Wet at 127**. The original-signal branch is excluded at that endpoint, so increasing the send adds only the effect layers. Automate Intensity for the build. At Intensity 0 the effect layers are muted.

**For inserts:** use Dry / Wet to blend the shaped original signal with the effects. At nonzero Intensity, the dry endpoint still includes the preset's filter and gain shaping; use Live's device switch for a complete bypass.

## The racks

| Preset | Main ingredients |
| --- | --- |
| **Twist in the Air** | Filtered original path and a long reverb bloom. |
| **Helium Bumping** | Eighth-note echoes with a reverb bloom around the delay. |
| **Glow Limit** | Reverb build-up with saturation on its wet path. |
| **Bass Melting Joy** | Eighth- and sixteenth-note delays with their own reverb blooms. |
| **Snack in the Bass** | Reverb, input-following noise, and a tempo-driven rising phaser. |
| **Broken Beats** | Both delay rates, input-following noise, and a tempo-driven rising phaser. |
| **Ta-Da Dynamite** | Reverb, both delay rates, noise, and a phaser sweep driven by Intensity. |

The delays follow Live's tempo. The noise layers use Vocoder's internal noise carrier and respond to the incoming audio. The tempo-driven phasers use an eight-bar Saw Up cycle.

## Sound and performance

These racks combine native Live processing with coordinated control curves. Reverb, saturation, noise, and phaser timbres are approximations of the intended effect behavior. Filter states crossfade through rack chains rather than continuously interpolating filter coefficients. No rendered audio null comparison has been performed.

The snapshot layers make these detailed racks relatively heavy. Begin with one instance when checking performance in your set.

All seven racks were loaded in Live, the Intensity endpoints were checked, and the Dry / Wet routing was verified. The packaging tool also checks native device classes, macro defaults, unique preset IDs, fully wet internal processors, and the dry-branch exclusion at full wet.

## Files and packaging

- `presets/` contains the editable `.adg` racks and their manifest.
- `scripts/package.py` validates the presets and creates the release ZIP and SHA-256 checksums using only Python's standard library.

```sh
python scripts/package.py
```

The output is `dist/Friendless-Dials-v1.0.0.zip` and `dist/SHA256SUMS.txt`. The ZIP includes the seven racks, manifest, this README, changelog, and license. It contains no plugin binaries, extracted plugin code, audio recordings, or Live Sets.

## License

The project-authored rack arrangements, documentation, and packaging code are available under the [MIT License](LICENSE). Ableton Live and its devices remain subject to Ableton's own terms. This independent project is not affiliated with Ableton.
