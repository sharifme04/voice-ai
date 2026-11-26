import os

from dotenv import load_dotenv
from flask import Flask, request, send_file, render_template
from google import genai
from gtts import gTTS
from io import BytesIO

# Load settings (like GEMINI_API_KEY) from the .env file
load_dotenv()

MODEL_NAME = "gemini-3.6-flash-preview"

# Answers are read out loud, so ask for short, plain-text replies
# (no markdown symbols like ** that gTTS would read as words).
SYSTEM_INSTRUCTION = (
    "Answer in two or three short sentences of plain text, "
    "without markdown, lists or special symbols."
)

app = Flask(__name__)

# The API key comes from GEMINI_API_KEY in the .env file.
# If it is missing, the app stops at startup with a clear message.
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def ask_question(content):
    """Send the user's text to Gemini and return its answer."""
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=content,
        config={"system_instruction": SYSTEM_INSTRUCTION},
    )

    if not response.text:
        raise ValueError("Gemini returned an empty answer")

    return response.text


def text_to_audio_file(text):
    tts = gTTS(text)
    audio_file = BytesIO()
    tts.write_to_fp(audio_file)
    audio_file.seek(0)
    return audio_file

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/speak', methods=['POST'])
def speak():
    sentence = request.form.get('sentence')

    if not sentence:
        return {"error": "Please provide a sentence"}, 400

    try:
        answer = ask_question(sentence)
    except Exception as error:
        app.logger.error("Gemini request failed: %s", error)
        return {"error": "Could not get an answer from Gemini"}, 502

    audio_file = text_to_audio_file(answer)
    return send_file(audio_file, mimetype='audio/mpeg')

if __name__ == '__main__':
    # Port 5001 because macOS AirPlay Receiver already uses port 5000
    app.run(debug=True, port=5001)
