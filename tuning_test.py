import time
import ctypes
import fluidsynth

synth = fluidsynth.Synth(samplerate=48000)
synth.start(driver="wasapi")
sound_id = synth.sfload("soundfonts/GeneralUser-GS.sf2")
synth.program_select(0, sound_id, 0, 0)

offsets = [0, 0, 0, 0, -50, 0, 0, 0, 0, 0, 0, -50]

pitches = []
for note in range(128):
    pitches.append(note * 100 + offsets[note % 12])

c_pitches = (ctypes.c_double * 128)(*pitches)
fluidsynth.fluid_synth_activate_key_tuning(synth.synth, 0, 0, b"quarter", c_pitches, 1)
fluidsynth.fluid_synth_activate_tuning(synth.synth, 0, 0, 0, 1)

print("Maqam Rast Do")
scale = [48, 50, 52, 53, 55, 57, 59,60, 62, 64, 65, 67, 69, 71, 72, 74, 76, 77, 79, 81, 83, 84]
for note in scale :
    synth.noteon(0, note, 100)
    time.sleep(1)
    synth.noteoff(0, note)

time.sleep(1)



synth.delete()