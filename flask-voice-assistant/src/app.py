from flask import Flask, render_template, request, jsonify
import webbrowser
import os
import wikipedia
import subprocess
import winreg
from datetime import datetime
import calendar
import random

app = Flask(__name__)

def get_spotify_path():
    try:
        key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\Spotify.exe")
        return winreg.QueryValue(key, None)
    except:
        return None

def get_vscode_path():
    try:
        key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\Code.exe")
        return winreg.QueryValue(key, None)
    except:
        return "code"

def open_application(app_name):
    app_paths = {
        "youtube": "https://www.youtube.com",
        "chatgpt": "https://chat.openai.com",
        "spotify": "spotify:", # Changed to use protocol handler
        "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "explorer": "explorer",
        "code": get_vscode_path(),
        "store": "explorer.exe shell:AppsFolder\Microsoft.WindowsStore_8wekyb3d8bbwe!App",
    }
    
    try:
        if app_name in ["youtube", "chatgpt"]:
            webbrowser.open(app_paths[app_name])
        elif app_name == "spotify":
            os.system(f"start {app_paths[app_name]}")  # Using Windows protocol handler
        elif app_name == "store":
            os.system(app_paths[app_name])
        else:
            subprocess.Popen(app_paths[app_name])
        return f"Opening {app_name}"
    except Exception as e:
        return f"Sorry, couldn't open {app_name}. Error: {str(e)}"

def get_current_datetime():
    now = datetime.now()
    return now.strftime("It's %I:%M %p on %B %d, %Y")

def get_calendar(year=None, month=None):
    if year is None or month is None:
        now = datetime.now()
        year = now.year
        month = now.month
    
    cal = calendar.month(year, month)
    month_name = calendar.month_name[month]
    return f"Calendar for {month_name} {year}:\n{cal}"

def get_greeting():
    hour = datetime.now().hour
    greeting = ""
    if 5 <= hour < 12:
        greeting = "Good morning"
    elif 12 <= hour < 17:
        greeting = "Good afternoon"
    else:
        greeting = "Good evening"
    
    follow_ups = [
        "How are you today?",
        "How may I assist you?",
        "What can I do for you?",
        "How can I help you today?"
    ]
    
    return f"{greeting}, sir. {random.choice(follow_ups)}"

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/command', methods=['POST'])
def process_command():
    command = request.json['command'].lower()
    response = "I'm not sure how to help with that."
    
    # Check for wake word
    if command.startswith("hey jarvis") or command.startswith("hi jarvis"):
        response = get_greeting()
        return jsonify({"response": response})
        
    if "open" in command:
        for app in ["youtube", "chatgpt", "spotify", "chrome", "explorer", "code", "store"]:
            if app in command:
                response = open_application(app)
                break
    
    elif "search" in command or "tell me about" in command:
        query = command.replace("search", "").replace("tell me about", "").strip()
        try:
            response = wikipedia.summary(query, sentences=2)
        except:
            response = "Sorry, I couldn't find that information."
    
    # New time and calendar commands
    elif any(word in command for word in ["time", "date", "what day"]):
        response = get_current_datetime()
    
    elif "calendar" in command:
        # Handle specific month requests like "show calendar for january 2024"
        words = command.split()
        year = None
        month = None
        
        # Try to extract year and month from command
        for word in words:
            if word.isdigit() and len(word) == 4:
                year = int(word)
            try:
                month_num = list(calendar.month_name).index(word.capitalize())
                if month_num != 0:
                    month = month_num
            except ValueError:
                continue
        
        response = get_calendar(year, month)
    
    return jsonify({"response": response})

if __name__ == '__main__':
    app.run(debug=True)