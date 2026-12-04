# Changelog

## 1.1.0 (unreleased)

- Optimized all seven stock racks by moving eligible fixed gains into chain mixers and removing redundant filter snapshots. Kept the public rack names, macros, and insert and Return routing.
- Verified all seven standalone imports and compared rendered insert and Return audio with v1.0.0. The largest measured Intensity ramp RMS difference was 0.132 dB.

## 1.0.0 — 2026-12-02

- First Friendless Dials release with seven native Ableton Live racks.
- Intensity macro coordinates each rack's filter, gain, and effect-layer curves.
- Master Dry / Wet removes the original-signal branch at 127 for Return-track use.
- Includes tempo-synced delays, reverb blooms, saturation, input-following noise, and rising phaser variations.
- Adds portable preset metadata, validation, deterministic packaging, and SHA-256 checksums.
