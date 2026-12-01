
import tkinter as tk
from tkinter import scrolledtext
import threading

from jarvis import listen, speak, respond, open_website, play_youtube

# Main window
root = tk.Tk()
root.title("JARVIS - Personal AI Assistant")
root.geometry("850x650")
root.configure(bg="#101827")
root.minsize(650, 500)

busy = False

# Colors
BG = "#101827"
PANEL = "#1b293b"
CYAN = "#00d9ff"
WHITE = "#ffffff"
MUTED = "#a8b6c8"

# Header
header = tk.Frame(root, bg=BG)
header.pack(fill=tk.X, pady=20)

title = tk.Label(
    header,
    text="J.A.R.V.I.S",
    font=("Arial", 28, "bold"),
    bg=BG,
    fg=CYAN
)
title.pack()

subtitle = tk.Label(
    header,
    text="PERSONAL VOICE ASSISTANT",
    font=("Arial", 10),
    bg=BG,
    fg=MUTED
)
subtitle.pack(pady=5)

# Status
status = tk.Label(
    root,
    text="● SYSTEM ONLINE",
    font=("Arial", 10, "bold"),
    bg=BG,
    fg="#00e676"
)
status.pack(pady=8)

# Chat area
chat = scrolledtext.ScrolledText(
    root,
    wrap=tk.WORD,
    font=("Arial", 12),
    bg=PANEL,
    fg=WHITE,
    insertbackground=WHITE,
    relief=tk.FLAT,
    state="disabled",
    padx=15,
    pady=15
)
chat.pack(fill=tk.BOTH, expand=True, padx=25, pady=15)


def add_message(sender, message):
    chat.config(state="normal")
    chat.insert(tk.END, f"{sender}: {message}\n\n")
    chat.config(state="disabled")
    chat.see(tk.END)


def process_command(command):
    global busy

    command = command.strip().lower()

    if not command:
        return

    root.after(0, add_message, "YOU", command)

    try:
        if play_youtube(command):
            pass
        elif open_website(command):
            pass
        else:
            respond(command)

    except Exception as error:
        print("JARVIS Error:", error)
        root.after(0, add_message, "JARVIS", "Something went wrong.")

    root.after(0, set_ready)


def set_ready():
    global busy
    busy = False
    status.config(text="● SYSTEM ONLINE", fg="#00e676")
    send_button.config(state="normal")
    voice_button.config(state="normal")


def send_message():
    global busy

    if busy:
        return

    command = entry.get().strip()

    if not command:
        return

    entry.delete(0, tk.END)

    busy = True
    status.config(text="● PROCESSING COMMAND", fg=CYAN)
    send_button.config(state="disabled")
    voice_button.config(state="disabled")

    threading.Thread(
        target=process_command,
        args=(command,),
        daemon=True
    ).start()


def start_voice():
    global busy

    if busy:
        return

    busy = True
    status.config(text="● LISTENING...", fg=CYAN)
    send_button.config(state="disabled")
    voice_button.config(state="disabled")

    def voice_task():
        try:
            command = listen()

            if command:
                process_command(command)
            else:
                root.after(0, set_ready)

        except Exception as error:
            print("Voice Error:", error)
            root.after(0, add_message, "JARVIS", "Microphone error.")
            root.after(0, set_ready)

    threading.Thread(target=voice_task, daemon=True).start()


# Input area
bottom = tk.Frame(root, bg=BG)
bottom.pack(fill=tk.X, padx=25, pady=20)

entry = tk.Entry(
    bottom,
    font=("Arial", 13),
    bg=PANEL,
    fg=WHITE,
    insertbackground=WHITE,
    relief=tk.FLAT
)
entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=12, padx=(0, 10))
entry.bind("<Return>", lambda event: send_message())

send_button = tk.Button(
    bottom,
    text="SEND",
    font=("Arial", 10, "bold"),
    bg=CYAN,
    fg="#101827",
    relief=tk.FLAT,
    padx=20,
    pady=10,
    command=send_message
)
send_button.pack(side=tk.LEFT, padx=5)

voice_button = tk.Button(
    bottom,
    text="🎤 VOICE",
    font=("Arial", 10, "bold"),
    bg="#263b52",
    fg=WHITE,
    relief=tk.FLAT,
    padx=18,
    pady=10,
    command=start_voice
)
voice_button.pack(side=tk.RIGHT)

add_message("JARVIS", "Hello! I am online. How can I help you?")

root.mainloop()

