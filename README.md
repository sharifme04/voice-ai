# Voice AI

Type a question, Gemini answers it, and the app reads the answer out loud.

## Setup on Windows

Use **Command Prompt** (cmd) and **Python 3.12** from python.org
(tick "Add python.exe to PATH" during install).

1. Open Command Prompt in this folder.

2. Create and activate a virtual environment:

   ```
   py -3.12 -m venv venv
   venv\Scripts\activate
   ```

3. Install the libraries:

   ```
   pip install -r requirements.txt google-genai python-dotenv
   ```

4. Create your `.env` file from the example and add your Gemini API key:

   ```
   copy .env.example .env
   notepad .env
   ```

   The file should contain one line, with no quotes or spaces:

   ```
   GEMINI_API_KEY=your-real-key
   ```

5. Run the app:

   ```
   python app.py
   ```

6. Open http://127.0.0.1:5001 in your browser.

Next time, you only need `venv\Scripts\activate` and `python app.py`.
