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
- FluidSynth 2.6.3 (program) in C:\tools\fluidsynth (bin folder added to PATH)
  + pyfluidsynth (Python link; it looks in C:\tools\fluidsynth\bin by itself)
- First SoundFont: GeneralUser GS 2.0.x, from schristiancollins.com/generaluser.php
  -> saved as soundfonts\GeneralUser-GS.sf2 (NOT in Git: *.sf2 is in .gitignore,
     re-download it if needed)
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

## What I learned about sound (FluidSynth)
- FluidSynth = software synthesizer: MIDI notes in -> audio out, using a SoundFont.
- SoundFont (.sf2) = file of recorded instrument sounds, organized in
  banks and programs. Bank 0 = standard instruments.
  Program numbers (counting from 0): 0 Piano, 48 Strings, 73 Flute, 104 Sitar.
- Test FluidSynth alone (no Python):
  fluidsynth -a wasapi -m winmidi soundfonts\GeneralUser-GS.sf2
  (at the > prompt: prog 0 104 to change instrument, quit to stop)
- Only ONE program at a time can read the Keyrig.
- Sample rate: my sound card works at 48000. Synth(samplerate=48000) avoids
  the harmless "wasapi: requested mode cannot be fully satisfied" lines.
- Latency (delay between key and sound): not noticeable with WASAPI.

## pyfluidsynth commands I know
- synth = fluidsynth.Synth()                   -> create the synthesizer
- synth.start(driver="wasapi")                 -> turn on sound output
- sound_id = synth.sfload("soundfonts/...sf2") -> load a SoundFont
- synth.program_select(channel, sound_id, bank, program) -> choose instrument
- synth.noteon(channel, note, velocity) / synth.noteoff(channel, note)
- synth.delete()                               -> switch off cleanly

## What I learned about quarter tones (Step 2)
- Cents: 1 semitone = 100 cents, 1 quarter tone = 50 cents, 1 octave = 1200.
- FluidSynth counts each key's pitch in cents from note 0: normally note N = N*100
  (note 64 = 6400). Half-flat E = 6400 - 50 = 6350.
- Pitch wheel bends the WHOLE channel (all notes together) -> not for maqam tuning.
  Per-note tuning changes only chosen notes; the wheel stays free for slides.
  Wheel values: -8192 (down) .. 0 (rest) .. 8191 (up).
- Notes repeat every 12: note % 12 = position in the octave
  (0 = C, 4 = E, 11 = B), whatever the octave.
- A maqam = 12 offsets in cents, one per note from C to B.
  Rast on C: offsets = [0, 0, 0, 0, -50, 0, 0, 0, 0, 0, 0, -50]
  (E and B half-flat). These 12 numbers = the future 12 buttons on screen.
- Recipe to apply a tuning on channel 0 (run ONCE, before the playing loop):
    pitches = []
    for note in range(128):
        pitches.append(note * 100 + offsets[note % 12])
    c_pitches = (ctypes.c_double * 128)(*pitches)
    fluidsynth.fluid_synth_activate_key_tuning(synth.synth, 0, 0, b"maqam", c_pitches, 1)
    fluidsynth.fluid_synth_activate_tuning(synth.synth, 0, 0, 0, 1)
  - activate_KEY_tuning = STORE the tuning (in slot bank 0, number 0)
  - activate_tuning     = SWITCH IT ON for a channel (here channel 0)
  - ctypes = translator so Python can call FluidSynth's raw C functions.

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
- variable = value   -> store something in a named box (= is NOT "equals")
- elif condition:    -> "else if": checked only when the checks above were false
- Python only finds some mistakes when it actually REACHES that line
  -> always test by really playing.
- Common typo: -- instead of == (TypeError: bad operand type for unary -).
- synth.delete without () does NOTHING. To run a command, always add ().
- list = [60, 62, 64] -> boxes numbered from 0. list[4] = box number 4.
  list.append(x) adds a box at the end. [] = empty list.
- range(128) -> numbers 0 to 127.   * multiply   % remainder (76 % 12 = 4)
- for note in scale: -> loop over a list. Repeated lines -> use a loop.
- Code inside a for loop runs every time; put one-time setup BEFORE the loop.
- import time / time.sleep(1) -> wait 1 second.
- Paths in Python: use / (works on Windows too).

## Files in the project
- project-notes.md   -> this file
- .gitignore         -> files Git must not save (__pycache__/, .venv/, *.sf2)
- requirements.txt   -> list of libraries for .venv
- soundfonts/        -> my .sf2 files (not saved in Git)
- show_notes.py      -> Step 0: prints only pressed notes (note + velocity) from the Keyrig
- play_test.py       -> Step 1: Python plays one note through FluidSynth
- play_keyboard.py   -> Step 1: Keyrig -> Python -> FluidSynth (I can play!)
                        + pitch bend wheel, Sitar sound
- tuning_test.py     -> Step 2: plays the Rast scale over two octaves (12 offsets)
- play_maqam.py      -> Step 2: play the Keyrig in maqam Rast (E and B half-flat)

## Roadmap
- [x] 0. Setup: Python, VS Code, Git. Print Keyrig notes on screen.
- [x] 1. First sound: play a SoundFont from the Keyrig.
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
Phase: 2 in progress (quarter tones).
Last thing done: play_maqam.py - I play the Keyrig in maqam Rast,
E and B half-flat in every octave, pitch wheel still works.
Next step: maqam presets (Rast, Bayati, Hijaz, Saba...) and switching
the tuning WHILE playing, without restarting the program.

## Questions / problems to remember
- Git warning "LF will be replaced by CRLF": harmless, it is the line-ending setting.
- Phase 8: check how to install python-rtmidi on the Raspberry Pi
  (no ready-made version for every Python; the Pi system package may be easier).
- Later: avoid writing the Keyrig name 'KeyRig 49 0' directly in the code
  (it can change, e.g. "KeyRig 49 1" if plugged in another USB port).