import time
import ctypes
import fluidsynth

synth = fluidsynth.Synth(samplerate=48000)
synth.start(driver="wasapi")
sound_id = synth.sfload("soundfonts/GeneralUser-GS.sf2")
synth.program_select(0, sound_id, 0, 0)

print("Normal E")
synth.noteon(0, 64, 100)
time.sleep(1.5)
synth.noteoff(0, 64)
time.sleep(0.5)

pitches = []
for note in range(128):
    pitches.append(note * 100)

pitches[64] = 6400 - 50

c_pitches = (ctypes.c_double * 128)(*pitches)
fluidsynth.fluid_synth_activate_key_tuning(synth.synth, 0, 0, b"quarter", c_pitches, 1)
fluidsynth.fluid_synth_activate_tuning(synth.synth, 0, 0, 0, 1)

print("E lowered by a quarter tone")
synth.noteon(0, 64, 100)
time.sleep(1.5)
synth.noteoff(0, 64)
time.sleep(1)

synth.delete()