const commandInput = document.getElementById("command");
const chatBox = document.getElementById("chatBox");
const statusText = document.getElementById("status");
const sendBtn = document.getElementById("sendBtn");

function addMessage(message, sender) {
    const div = document.createElement("div");

    div.className = sender === "You"
        ? "user-message"
        : "jarvis-message";

    div.textContent = sender + ": " + message;

    chatBox.appendChild(div);
    chatBox.scrollTop = chatBox.scrollHeight;
}

async function sendCommand() {
    const command = commandInput.value.trim();

    if (command === "") return;

    addMessage(command, "You");

    commandInput.value = "";
    statusText.textContent = "JARVIS is thinking...";
    document.querySelector(".orb-container").classList.add("listening");
    sendBtn.disabled = true;

    try {
        const response = await fetch("/command", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ command: command })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.reply || "Server error");
        }

        
	addMessage(data.reply, "JARVIS");
	speakText(data.reply);
        statusText.textContent = "Your personal AI assistant";
        document.querySelector(".orb-container").classList.remove("listening");
    } catch (error) {
        addMessage("Unable to connect. Please check the server.", "JARVIS");
        statusText.textContent = "Connection error";
    }

  document.querySelector(".orb-container").classList.remove("listening");
    sendBtn.disabled = false;
}

commandInput.addEventListener("keydown", function(event) {
    if (event.key === "Enter") {
        sendCommand();
    }
});
function startListening() {
    const SpeechRecognition =
        window.SpeechRecognition ||
        window.webkitSpeechRecognition;

    if (!SpeechRecognition) {
        alert("Speech recognition is not supported. Please use Chrome.");
        return;
    }

    const recognition = new SpeechRecognition();

    recognition.lang = "en-IN";
    recognition.continuous = false;
    recognition.interimResults = false;

    statusText.textContent = "Listening...";
    document.querySelector(".orb-container").classList.add("listening");

    recognition.start();

    recognition.onresult = function(event) {
        const spokenText = event.results[0][0].transcript;

        commandInput.value = spokenText;
        sendCommand();
    };

    recognition.onerror = function() {
        statusText.textContent = "Could not hear you. Try again.";
        document.querySelector(".orb-container").classList.remove("listening");
    };

    recognition.onend = function() {
        document.querySelector(".orb-container").classList.remove("listening");
    };
}

function speakText(message) {
    if (!("speechSynthesis" in window)) {
        console.log("Speech synthesis is not supported.");
        return;
    }

    window.speechSynthesis.cancel();

    const speech = new SpeechSynthesisUtterance(message);

    speech.lang = "en-IN";
    speech.rate = 0.95;
    speech.pitch = 1;
    speech.volume = 1;

    const voices = window.speechSynthesis.getVoices();

    const indianVoice = voices.find(voice =>
        voice.lang.toLowerCase() === "en-in"
    );

    if (indianVoice) {
        speech.voice = indianVoice;
    }

    window.speechSynthesis.speak(speech);
}
function clearChat() {
    chatBox.innerHTML = "";
    addMessage("Chat cleared. How can I help you?", "JARVIS");
    window.speechSynthesis.cancel();
}
