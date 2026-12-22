from gtts import gTTS

text = input("Write what you would like to say: ")

tts = gTTS(text=text, lang="en")

tts.save("speech.mp3")

print("Speech saved as speech.mp3")