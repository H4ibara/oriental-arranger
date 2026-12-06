import time
import fluidsynth

synth = fluidsynth.Synth()
synth.start(driver="wasapi")

sound_id = synth.sfload("soundfonts/GeneralUser-GS.sf2")
synth.program_select(0, sound_id, 0, 0)

synth.noteon(0, 60, 100)
time.sleep(1)
synth.noteoff(0, 60)

time.sleep(1)
synth.delete()