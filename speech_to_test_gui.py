import tkinter as tk
from tkinter import scrolledtext
import speech_recognition as sr
from datetime import datetime
import threading

recognizer = sr.Recognizer()

class SpeechToTextGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Speech-to-Text GUI")
        self.root.geometry("500x400")
        
        self.text_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=60, height=20)
        self.text_area.pack(padx=10, pady=10)

        self.start_btn = tk.Button(root, text="Start Recording", command=self.start_recording)
        self.start_btn.pack(pady=5)

        self.stop_btn = tk.Button(root, text="Stop Recording", command=self.stop_recording)
        self.stop_btn.pack(pady=5)

        self.recording = False
        self.file_name = f"transcript_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"

    def start_recording(self):
        self.recording = True
        threading.Thread(target=self.record).start()

    def stop_recording(self):
        self.recording = False

    def record(self):
        with open(self.file_name, "w", encoding="utf-8") as file:
            while self.recording:
                try:
                    with sr.Microphone() as source:
                        recognizer.adjust_for_ambient_noise(source, duration=0.5)
                        audio = recognizer.listen(source)
                        text = recognizer.recognize_google(audio)
                        text = text.capitalize()

                        self.text_area.insert(tk.END, text + "\n")
                        self.text_area.see(tk.END)
                        file.write(text + "\n")
                except sr.UnknownValueError:
                    self.text_area.insert(tk.END, "❌ Could not understand audio. Please try again.\n")
                except Exception as e:
                    self.text_area.insert(tk.END, f"⚠️ Error: {e}\n")

if __name__ == "__main__":
    root = tk.Tk()
    app = SpeechToTextGUI(root)
    root.mainloop()

