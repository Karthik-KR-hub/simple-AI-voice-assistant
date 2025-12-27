import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
import threading

def speak(text):
    print("Assistant:", text)
    # Create a new engine each time
    engine = pyttsx3.init()
    engine.setProperty('rate', 170)
    engine.say(text)
    engine.runAndWait()
    engine.stop()  # ensure engine releases audio resources

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening... (speak now)")
        r.adjust_for_ambient_noise(source, duration=0.5)
        audio = r.listen(source)
    try:
        command = r.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except:
        return ""

def open_website(url):
    webbrowser.open(url)

speak("Hello, I am your voice assistant")

while True:
    command = listen()

    if "open google" in command:
        speak("Opening Google")
        threading.Thread(target=open_website, args=("https://www.google.com",)).start()

    elif "open youtube" in command:
        speak("Opening YouTube")
        threading.Thread(target=open_website, args=("https://www.youtube.com",)).start()

    elif "time" in command:
        time_now = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {time_now}")

    elif "exit" in command or "stop" in command or "bye" in command:
        speak("Goodbye")
        break

    elif "hello" in command or "stop" in command:
        speak("hello karthik how can i help you")

    elif "my fat friend" in command:
        speak("your fat ass friend is mohammed suhail")

    elif command != "":
        speak("I did not understand")