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
- Language: Python 3.14 (not 3.15 yet: libraries like Kivy need time to support it)
- Sound engine: FluidSynth (plays .sf2 SoundFonts, supports per-note tuning)
- MIDI input: mido
- Touch interface: Kivy (planned)
- Version control: Git + GitHub
- Formats: open formats first (.sf2/.sfz sounds, MIDI-based styles).
  Korg PA700 file import = optional research at the very end
  (sounds are in the Korg ROM, style format is not documented).
- No GitHub Copilot: I write and understand the code myself.

## My setup (Windows 11 PC)
- Python 3.14.10, installed with the Python install manager (Microsoft Store)
- VS Code 1.148.0 + Python extension (Microsoft)
- Git 2.56.1 (default editor: VS Code, default branch: main)
- GitHub account: H4ibara
- Project folder: C:\Users\abdel\Projects\oriental-arranger
- GitHub repo: https://github.com/H4ibara/oriental-arranger
- Open Terminal normally (not as Administrator).

## Git commands I know
- git status                  -> what changed? (always safe)
- git add .                   -> stage all changes for the next save point
- git commit -m "message"     -> create a save point
- git log --oneline           -> show the history
- git push                    -> send my commits to GitHub
- (one time only: git init, git remote add origin ..., git push -u origin main)

## Roadmap
- [ ] 0. Setup: Python, VS Code, Git. Print Keyrig notes on screen.
  - [x] 0a. Install Python, VS Code, Git, create GitHub account
  - [x] 0b. Project folder, first commit, pushed to GitHub
  - [ ] 0c. First program: print Keyrig notes on screen (mido)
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
Phase: 0 (setup done, first program next)
Last thing done: tools installed, project on GitHub (first commit 3df6155).
Next step: 0c. Create a virtual environment (.venv), install mido,
connect the Keyrig 49 and print the notes I play.

## Questions / problems to remember
- Git warning "LF will be replaced by CRLF": harmless, it is the line-ending setting.
