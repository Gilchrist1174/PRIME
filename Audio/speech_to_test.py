import whisper


class SpeechToText:

    def __init__(self, model_size="base"):

        print("Chargement du modèle Whisper...")

        self.model = whisper.load_model(model_size)

        print("✅ Whisper prêt")


    def transcribe(self, audio_file):

        print("🎧 Analyse audio...")

        result = self.model.transcribe(
            audio_file,
            language="fr"
        )

        text = result["text"]

        return text



if __name__ == "__main__":


    stt = SpeechToText()


    text = stt.transcribe(
        "test.wav"
    )


    print("\n📝 Texte détecté :")
    print(text)