from microphone import Microphone

mic = Microphone()

audio = mic.listen(duration=5)

volume = mic.volume(audio)

print("Volume :", volume)

if mic.is_speaking(audio):
    print("🗣️ Voix détectée")
else:
    print("🔇 Silence")

mic.save(
    audio,
    "test.wav"
)