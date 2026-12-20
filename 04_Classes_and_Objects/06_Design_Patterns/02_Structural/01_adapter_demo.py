# Incompatible class (only has .output_sound())
class OldRadio:
    def output_sound(self):
        return "Classic Rock FM"


# Translator class (exposes .play_audio() that the speaker expects)
class RadioAdapter:
    def __init__(self, radio):
        self.radio = radio

    def play_audio(self):
        return self.radio.output_sound()


# App code that only knows how to call .play_audio()
class Speaker:
    def connect(self, source):
        print(f"Playing: {source.play_audio()}")


adapter = RadioAdapter(OldRadio())
Speaker().connect(adapter)  # Playing: Classic Rock FM