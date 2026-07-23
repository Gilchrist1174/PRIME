import whisper
import logging

logging.basicConfig(level=logging.INFO)

print("Chargement PRIME Speech AI...")

model = whisper.load_model("base")

print("PRIME Speech AI READY")


def transcribe_audio(audio_file):
    result = model.transcribe(
        audio_file,
        language="fr"
    )
    return result["text"]


# Compatibilité
transcribe = transcribe_audio


if __name__ == "__main__":
    print("Module transcription opérationnel")