# filepath: /flask-voice-assistant/flask-voice-assistant/README.md
# Flask Voice Assistant

This project is a voice assistant application built using Flask and the Gemini API. It allows users to interact with the assistant through voice commands and receive audio responses.

## Project Structure

```
flask-voice-assistant
├── src
│   ├── app.py                # Entry point of the Flask application
│   ├── config.py             # Configuration settings for the application
│   ├── services               # Package containing service modules
│   │   ├── __init__.py       # Initializes the services package
│   │   ├── gemini_service.py  # Interacts with the Gemini API
│   │   ├── speech_service.py   # Handles speech recognition
│   │   └── tts_service.py      # Manages text-to-speech conversion
│   ├── static                 # Static files (CSS, JS)
│   │   ├── css
│   │   │   └── style.css      # Styles for the web application
│   │   └── js
│   │       └── main.js        # Client-side JavaScript code
│   └── templates              # HTML templates
│       ├── base.html          # Base template for the web application
│       └── index.html         # Main template for the application
├── .env                       # Environment variables (API keys, etc.)
├── .gitignore                 # Files and directories to ignore by Git
├── requirements.txt           # Project dependencies
└── README.md                  # Project documentation
```

## Setup Instructions

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd flask-voice-assistant
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up your environment variables in the `.env` file. Make sure to include your Gemini API key.

5. Run the application:
   ```bash
   python src/app.py
   ```

## Usage

- Open your web browser and navigate to `http://localhost:5000`.
- Use the voice assistant by speaking commands and receiving audio responses.

## License

This project is licensed under the MIT License.