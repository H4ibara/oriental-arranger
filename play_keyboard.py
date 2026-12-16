import mido 
import fluidsynth

synth = fluidsynth.Synth()
synth.start(driver="wasapi")
sound_id = synth.sfload("soundfonts/GeneralUser-GS.sf2")
synth.program_select(0, sound_id, 0, 104)

with mido.open_input('KeyRig 49 0') as keyboard:
    print("Play your Keyrig! (Ctrl+C to stop)")
    for message in keyboard:
        if message.type == 'note_on' and message.velocity > 0:
            synth.noteon(0, message.note, message.velocity)
        elif message.type == 'note_on' and message.velocity == 0:
            synth.noteoff(0, message.note)
        elif message.type == 'note_off':
            synth.noteoff(0, message.note)
        elif message.type == 'pitchwheel':
            synth.pitch_bend(0, message.pitch)

