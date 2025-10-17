import speech_recognition as sr
from datetime import datetime

# Initialize recognizer
recognizer = sr.Recognizer()

print("\n🎙️ Speech-to-Text Converter\n")
print("Speak something... (Press Ctrl + C to stop)\n")

# Create a file to store transcripts
file_name = f"transcript_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"

with open(file_name, "w", encoding="utf-8") as file:
    while True:
        try:
            with sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                print("Listening...")
                audio = recognizer.listen(source)

                # Convert speech to text
                text = recognizer.recognize_google(audio)
                text = text.capitalize()

                print(f"🗣️ You said: {text}")
                file.write(text + "\n")

        except sr.UnknownValueError:
            print("❌ Could not understand audio. Please try again.")
        except KeyboardInterrupt:
            print("\n🛑 Recording stopped. Transcript saved to:", file_name)
            break
