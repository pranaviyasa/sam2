import tkinter as tk
from tkinter import scrolledtext
import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import wikipedia
import threading

# Voice engine
engine = pyttsx3.init()

# Speak function
def speak(text):
    engine.say(text)
    engine.runAndWait()

# Update text area
def update_text(message):
    text_area.insert(tk.END, message + "\n")
    text_area.see(tk.END)

# Listen function
def take_command():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        status_label.config(text="Listening...")
        window.update()

        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        status_label.config(text="Recognizing...")
        command = recognizer.recognize_google(audio)
        update_text("You said: " + command)

        return command.lower()

    except:
        update_text("Sorry, I didn't understand.")
        return ""

# Voice assistant logic
def run_assistant():
    speak("Hello! I am your Python Voice Assistant")
    update_text("Assistant Started...")

    while True:
        command = take_command()

        if "hello" in command:
            response = "Hello! How can I help you?"
            speak(response)
            update_text(response)

        elif "time" in command:
            time = datetime.datetime.now().strftime("%I:%M %p")
            response = f"The time is {time}"
            speak(response)
            update_text(response)

        elif "open google" in command:
            speak("Opening Google")
            webbrowser.open("https://www.google.com")
            update_text("Opening Google...")

        elif "open youtube" in command:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")
            update_text("Opening YouTube...")

        elif "wikipedia" in command:
            speak("Searching Wikipedia")
            command = command.replace("wikipedia", "")
            try:
                result = wikipedia.summary(command, sentences=2)
                speak(result)
                update_text(result)
            except:
                update_text("No results found.")

        elif "exit" in command or "stop" in command:
            speak("Goodbye!")
            update_text("Assistant Closed.")
            break

# Run assistant in thread
def start_assistant():
    thread = threading.Thread(target=run_assistant)
    thread.start()

# GUI Window
window = tk.Tk()
window.title("Python Voice Assistant")
window.geometry("500x500")
window.configure(bg="lightblue")

# Title
title = tk.Label(
    window,
    text="🎙 Python Voice Assistant",
    font=("Arial", 18, "bold"),
    bg="lightblue"
)
title.pack(pady=10)

# Status Label
status_label = tk.Label(
    window,
    text="Click Start",
    font=("Arial", 12),
    bg="lightblue"
)
status_label.pack()

# Start Button
start_button = tk.Button(
    window,
    text="Start Listening",
    font=("Arial", 12),
    command=start_assistant
)
start_button.pack(pady=10)

# Text Area
text_area = scrolledtext.ScrolledText(
    window,
    width=50,
    height=15,
    font=("Arial", 10)
)
text_area.pack(pady=10)

# Run App
window.mainloop()