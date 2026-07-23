import sounddevice as sd
import soundfile as sf


class Microphone:

    def __init__(self, sample_rate=16000, channels=1):

        self.sample_rate = sample_rate
        self.channels = channels


    def list_devices(self):

        print(sd.query_devices())


    def record(self, duration=3):

        print("🎤 PRIME écoute...")


        audio = sd.rec(
            int(duration * self.sample_rate),
            samplerate=self.sample_rate,
            channels=self.channels,
            dtype="float32"
        )


        sd.wait()


        print("✅ Audio capturé")


        return audio



    def save(self, audio, filename="record.wav"):

        sf.write(
            filename,
            audio,
            self.sample_rate
        )


        print(
            f"💾 Sauvegardé : {filename}"
        )



# Test uniquement si on lance directement ce fichier

if __name__ == "__main__":


    mic = Microphone()


    mic.list_devices()


    audio = mic.record(5)


    mic.save(
        audio,
        "test.wav"
    )