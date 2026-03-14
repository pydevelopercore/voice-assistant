import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source)
        command = r.recognize_google(audio)
        return command.lower()

while True:
    command = take_command()
    if "youtube" in command:
        webbrowser.open("https://youtube.com")
        speak("Opening YouTube")
    elif "time" in command:
        time = datetime.datetime.now().strftime("%H:%M")
        speak("The time is " + time)
    elif "stop" in command:
        speak("Goodbye")
        break
