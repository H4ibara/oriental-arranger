# Oriental Arranger – Project Notes

## The goal
Build my own arranger software, inspired by the Korg PA700 Oriental, played with my
M-Audio Keyrig 49 (USB MIDI keyboard).
- Stage 1: software on Windows PC.
- Stage 2: same software on a Raspberry Pi with my 7" HDMI touch screen (800x480),
  so I can play without a PC: just Keyrig 49 + Raspberry Pi + touch screen.
- Load new sounds and styles from USB stick or SD card.

## Most important feature
Oriental scale (quarter tones) always visible on screen: 12 note buttons, switch any
note by a quarter tone at any moment while playing, without changing files.
Maqam presets (Rast, Bayati, Hijaz, Saba...). Applies to the accompaniment too.

## How I want to work
- I am learning. Go step by step, one small feature at a time.
- Only build the PA700 features I really use, one by one, and make sure I
  understand each one before moving on.
- Explain every line of code. I run the code myself on my PC.
- Guide me with Git (I have never used it).
- At the end of each step: a small exercise, and an updated version of this file.

## Technology decisions
- Language: Python
- Sound engine: FluidSynth (plays .sf2 SoundFonts, supports per-note tuning)
- MIDI input: mido
- Touch interface: Kivy (planned)
- Version control: Git + GitHub
- Formats: open formats first (.sf2/.sfz sounds, MIDI-based styles).
  Korg PA700 file import = optional research at the very end
  (sounds are in the Korg ROM, style format is not documented).

## Roadmap
- [ ] 0. Setup: Python, VS Code, Git. Print Keyrig notes on screen.
- [ ] 1. First sound: play a SoundFont from the Keyrig.
- [ ] 2. Quarter tones: 12-button tuning, maqam presets, live switching.
- [ ] 3. Touch interface (800x480).
- [ ] 4. Keyboard setup: split, layers, volumes.
- [ ] 5. Style engine (feature by feature: rhythm, bass, chords, intro, variations, fills, ending...).
- [ ] 6. Mixer and effects.
- [ ] 7. Load sounds/styles from USB/SD.
- [ ] 8. Raspberry Pi port (auto-start, full screen, USB audio interface).
- [ ] 9. Optional: Korg file research.

## Hardware notes
- Raspberry Pi 5 (4 or 8 GB) + official power supply + cooler. Buy only at phase 8.
- Pi 5 has no headphone jack: need a USB audio interface or DAC HAT.

## Current status
Phase: 0 (not started)
Last thing done: project planned.
Next step: install Python, VS Code and Git on Windows.

## Questions / problems to remember
-
