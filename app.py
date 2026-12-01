
from flask import Flask, render_template, request, jsonify
import webbrowser
import datetime
import subprocess
import urllib.parse

app = Flask(__name__)


def handle_command(command):
    command = command.lower().strip()

    websites = {
        "google": "https://www.google.com",
        "youtube": "https://www.youtube.com",
        "instagram": "https://www.instagram.com",
        "whatsapp": "https://web.whatsapp.com",
        "github": "https://github.com",
        "gmail": "https://mail.google.com"
    }

    if "whatsapp" in command:
        if "open" in command:
            webbrowser.open(websites["whatsapp"])
            return "Opening WhatsApp Web. Messaging is not enabled."
        return "I can only open WhatsApp Web. Messaging is disabled."

    if "open" in command:
        for name, url in websites.items():
            if name in command:
                webbrowser.open(url)
                return "Opening " + name.capitalize() + "."

        if "calculator" in command:
            try:
                subprocess.Popen(["gnome-calculator"])
                return "Opening calculator."
            except FileNotFoundError:
                return "Calculator was not found."

        if "files" in command:
            try:
                subprocess.Popen(["nautilus"])
                return "Opening file manager."
            except FileNotFoundError:
                return "File manager was not found."

    if command.startswith("play ") or command.startswith("search youtube for "):
        phrases = ["search youtube for ", "play video ", "play "]

        for phrase in phrases:
            if command.startswith(phrase):
                query = command[len(phrase):].strip()
                if query:
                    url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote_plus(query)
                    webbrowser.open(url)
                    return "Here are the YouTube results for " + query

    if "hello" in command or "hi jarvis" in command:
        return "Hello! I am JARVIS. How can I help you?"

    if "how are you" in command:
        return "I am working perfectly. Thank you."

    if "your name" in command:
        return "My name is JARVIS, your personal assistant."

    if "time" in command:
        return "The time is " + datetime.datetime.now().strftime("%I:%M %p")

    if "date" in command:
        return "Today is " + datetime.datetime.now().strftime("%d %B %Y")

    if "help" in command:
        return "You can ask me to open websites, search YouTube, tell the time or date, open calculator, or open files."

    return "I don't know that command yet."


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/command", methods=["POST"])
def command():
    data = request.get_json(silent=True) or {}
    user_command = data.get("command", "").strip()

    if not user_command:
        return jsonify({"reply": "Please enter a command."}), 400

    reply = handle_command(user_command)
    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(debug=True)

