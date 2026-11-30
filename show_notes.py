import mido

with mido.open_input('KeyRig 49 0') as keyboard:
    print("Listening to the KeyRig... Play some notes! (Ctrl+C to stop)")
    for message in keyboard:
        if message.type == 'note_on' and message.velocity>0 :
            print("Note:", message.note, "Velocity:", message.velocity)
