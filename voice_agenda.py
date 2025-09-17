import speech_recognition as sr
import pyttsx3

# Initialize recognizer and speaker
recognizer = sr.Recognizer()
engine = pyttsx3.init()

agenda = []  # to store tasks

def speak(text):
    engine.say(text)
    engine.runAndWait()

def take_command():
    try:
        with sr.Microphone() as source:
            print("🎤 Listening... Speak your task:")
            recognizer.adjust_for_ambient_noise(source)
            audio = recognizer.listen(source)
            task = recognizer.recognize_google(audio)
            print("✅ You said:", task)
            return task
    except Exception as e:
        print("❌ Error:", e)
        return None

def save_agenda():
    with open("agenda.txt", "w") as f:
        for i, task in enumerate(agenda, 1):
            f.write(f"{i}. {task}\n")
    print("💾 Agenda saved to agenda.txt")
    speak("Agenda saved successfully")

# Main program
speak("Hello! I am your voice agenda assistant.")
while True:
    speak("Say a task or say stop to finish.")
    command = take_command()
    if command:
        if "stop" in command.lower():
            save_agenda()
            break
        else:
            agenda.append(command)
            speak("Task added")
