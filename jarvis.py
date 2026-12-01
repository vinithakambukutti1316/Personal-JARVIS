
import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
import urllib.parse
import subprocess

# Voice setup
engine = pyttsx3.init("espeak")
engine.setProperty("rate", 150)
engine.setProperty("volume", 1.0)

recognizer = sr.Recognizer()


def speak(message):
    print("JARVIS:", message)
    engine.say(message)
    engine.runAndWait()


def listen():
    with sr.Microphone() as source:
        print("\nJARVIS: Waiting for your voice...")

        recognizer.pause_threshold = 2.0
        recognizer.non_speaking_duration = 1.0

        try:
            audio = recognizer.listen(
                source,
                timeout=None,
                phrase_time_limit=40
            )

            command = recognizer.recognize_google(
                audio,
                language="en-IN"
            )

            print("YOU:", command)
            return command.lower()

        except sr.UnknownValueError:
            speak("Sorry, I could not understand. Please repeat.")
            return ""

        except sr.RequestError:
            speak("Internet connection problem.")
            return ""


def open_website(command):
    websites = {
        "youtube": "https://www.youtube.com",
        "google": "https://www.google.com",
        "instagram": "https://www.instagram.com",
        "whatsapp": "https://web.whatsapp.com",
        "github": "https://github.com",
        "gmail": "https://mail.google.com"
    }

    # Only open WhatsApp when the user asks to open it.
    if "whatsapp" in command:
        if "open" in command:
            webbrowser.open("https://web.whatsapp.com")
            speak("Opening WhatsApp.")
            return True
        else:
            speak("I can only open WhatsApp. Messaging is not enabled.")
            return True

    for name, url in websites.items():
        if name != "whatsapp" and name in command and "open" in command:
            webbrowser.open(url)
            speak("Opening " + name)
            return True

    return False


def play_youtube(command):
    phrases = ["play ", "search youtube for ", "play video "]

    for phrase in phrases:
        if phrase in command:
            song = command.split(phrase, 1)[1].strip()

            if song:
                query = urllib.parse.quote_plus(song)
                url = (
                    "https://www.youtube.com/results?search_query="
                    + query
                )
                webbrowser.open(url)
                speak("Here are the YouTube results for " + song)
                return True

    return False


def respond(command):

    if "hello" in command or "hi jarvis" in command:
        speak("Hello! I am JARVIS. How can I help you?")

    elif "how are you" in command:
        speak("I am working perfectly. Thank you.")

    elif "your name" in command:
        speak("My name is JARVIS, your personal assistant.")

    elif "time" in command:
        now = datetime.datetime.now().strftime("%I:%M %p")
        speak("The time is " + now)

    elif "date" in command:
        today = datetime.datetime.now().strftime("%d %B %Y")
        speak("Today is " + today)

    elif "open calculator" in command:
        try:
            subprocess.Popen(["gnome-calculator"])
            speak("Opening calculator.")
        except FileNotFoundError:
            speak("Calculator was not found.")

    elif "open files" in command:
        try:
            subprocess.Popen(["nautilus"])
            speak("Opening file manager.")
        except FileNotFoundError:
            speak("File manager was not found.")

    elif "help" in command:
        speak(
            "You can ask me to open websites, "
            "play YouTube searches, tell the time or date, "
            "open calculator, or open files."
        )

    else:
        speak("I don't know that command yet.")


def main():
    speak("JARVIS is online. I am ready.")

    while True:
        command = listen()

        if not command:
            continue

        if any(word in command for word in [
            "exit jarvis", "stop jarvis", "goodbye"
        ]):
            speak("Goodbye. Shutting down.")
            break

        if play_youtube(command):
            continue

        if open_website(command):
            continue

        respond(command)


if __name__ == "__main__":
    main()

