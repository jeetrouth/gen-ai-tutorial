let isListening = false;
const micBtn = document.getElementById("mic-btn");
const commandText = document.getElementById("command-text");
const responseText = document.getElementById("response-text");
const statusIndicator = document.getElementById("status-indicator");

micBtn.addEventListener("click", () => {
    toggleListening();
});

function toggleListening() {
    if (!isListening) {
        startListening();
    } else {
        stopListening();
    }
}

function startListening() {
    isListening = true;
    micBtn.classList.add("listening");
    statusIndicator.textContent = "Listening...";
    
    const recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
    recognition.lang = "en-US";
    recognition.continuous = false;
    recognition.start();

    recognition.onresult = async (event) => {
        const command = event.results[0][0].transcript.toLowerCase();
        commandText.innerHTML = `<div class="user-command">🗣️ You said: ${command}</div>`;

        try {
            const response = await executeCommand(command);
            // Add typing animation for JARVIS responses
            displayResponseWithTyping(response);
        } catch (error) {
            displayResponse("Sorry, I couldn't process that command.");
        }
        
        stopListening();
    };

    recognition.onerror = (event) => {
        console.error("Speech recognition error:", event.error);
        stopListening();
    };
}

function stopListening() {
    isListening = false;
    micBtn.classList.remove("listening");
    statusIndicator.textContent = "Click mic to start";
}

async function executeCommand(command) {
    const res = await fetch("/command", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ command }),
    });
    
    const data = await res.json();
    return data.response;
}

// Add typing animation effect
async function displayResponseWithTyping(message) {
    const response = document.createElement('div');
    response.className = 'assistant-response';
    response.innerHTML = '🤖 ';
    responseText.appendChild(response);

    const messageChars = message.split('');
    for (const char of messageChars) {
        await new Promise(resolve => setTimeout(resolve, 30));
        response.innerHTML += char;
    }
}

function displayResponse(message) {
    // Handle calendar formatting
    if (message.includes("Calendar for")) {
        message = message.replace(/\n/g, '<br>');
        message = `<pre class="calendar-display">${message}</pre>`;
    }
    responseText.innerHTML = `<div class="assistant-response">🤖 ${message}</div>`;
}