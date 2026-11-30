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
- Language: Python 3.12 for this project (in .venv).
  Why not 3.14: python-rtmidi (needed by mido) only has ready-made Windows
  versions up to 3.12. Python 3.14 is also installed but not used here.
- Sound engine: FluidSynth (plays .sf2 SoundFonts, supports per-note tuning)
- MIDI input: mido 1.3.3 + python-rtmidi 1.5.8
- Touch interface: Kivy (planned)
- Version control: Git + GitHub
- Formats: open formats first (.sf2/.sfz sounds, MIDI-based styles).
  Korg PA700 file import = optional research at the very end
  (sounds are in the Korg ROM, style format is not documented).
- No GitHub Copilot: I write and understand the code myself.

## My setup (Windows 11 PC)
- Python 3.12.10 (project) and 3.14.10, installed with the Python install manager
- VS Code 1.148.0 + Python extension (Microsoft)
- Git 2.56.1 (default editor: VS Code, default branch: main)
- GitHub account: H4ibara
- Project folder: C:\Users\abdel\Projects\oriental-arranger
- GitHub repo: https://github.com/H4ibara/oriental-arranger
- Open Terminal normally (not as Administrator).
- PowerShell execution policy set to RemoteSigned (CurrentUser), needed to activate .venv.
- Keyrig MIDI input name: 'KeyRig 49 0'

## Daily routine (start of each session)
1. Open the project folder in VS Code.
2. In the terminal: .venv\Scripts\Activate.ps1  -> prompt shows (.venv)
3. Bottom-right of VS Code should show 3.12.10 ('.venv').
4. Run a program: python name_of_file.py   (stop it with Ctrl+C)

## Commands I know
Git:
- git status                  -> what changed? (always safe)
- git diff                    -> show exactly what changed (q to quit)
- git add .                   -> stage all changes for the next save point
- git commit -m "message"     -> create a save point
- git log --oneline           -> show the history
- git push                    -> send my commits to GitHub
- Rhythm: add -> commit -> push
Python / pip:
- py install 3.12             -> install a Python version
- py -V:3.12 -m venv .venv    -> create the project's virtual environment
- pip install name            -> install a library into the active .venv
- pip freeze > requirements.txt -> save the list of libraries (rebuild with
                                   pip install -r requirements.txt)

## What I learned about MIDI
- note_on = key pressed. note = key number (60 = middle C, +1 = one semitone).
- velocity = how hard (1-127). The Keyrig sends note_on with velocity=0 for
  "key released" (instead of note_off). Must handle both!
- channel: 16 channels; mido counts 0-15 (channel=0 is "channel 1").
- time: only for MIDI files, ignore for live playing.
- Traceback: read from the bottom up. KeyboardInterrupt = I pressed Ctrl+C.
- Not every message has a velocity: pitchwheel / control_change don't.
  Asking for message.velocity on them -> AttributeError (crash).

## What I learned about Python
- import name        -> load a library
- with ... as name:  -> open something, close it automatically at the end
- for x in things:   -> loop, repeat the indented lines for each item
- if condition:      -> run the indented lines only when the condition is true
- ==  "is equal to"   >  "greater than"   and  "both must be true"
- With "and", Python checks the left side first and skips the right side if
  the left is false. So check message.type BEFORE message.velocity.
- message.type, message.note, message.velocity -> read parts of a message
- print("Note:", 59) -> several things separated by commas
- Indentation (spaces at the start of lines) matters in Python.

## Files in the project
- project-notes.md   -> this file
- .gitignore         -> files Git must not save (__pycache__/, .venv/)
- requirements.txt   -> list of libraries for .venv
- show_notes.py      -> Step 0: prints only pressed notes (note + velocity) from the Keyrig

## Roadmap
- [x] 0. Setup: Python, VS Code, Git. Print Keyrig notes on screen.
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
Phase: 0 done. Starting phase 1.
Last thing done: show_notes.py prints only the notes I press on the Keyrig
(exercise done, fixed the pitch-wheel crash by checking message.type first).
Next step: 1. Install FluidSynth, download a first SoundFont (.sf2),
and hear a sound when I press a key.

## Questions / problems to remember
- Git warning "LF will be replaced by CRLF": harmless, it is the line-ending setting.
- Phase 8: check how to install python-rtmidi on the Raspberry Pi
  (no ready-made version for every Python; the Pi system package may be easier).
- Later: avoid writing the Keyrig name 'KeyRig 49 0' directly in the code
  (it can change, e.g. "KeyRig 49 1" if plugged in another USB port).