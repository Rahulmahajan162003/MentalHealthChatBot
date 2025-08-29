import os
from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
from dotenv import load_dotenv

# --- 1. CONFIGURE THE API KEY (SECURE METHOD) ---
# Load the secret key from the .env file
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

# Check if the API key is available
if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found. Make sure you have a .env file with the key.")
    
genai.configure(api_key=API_KEY)

# --- 2. THIS IS THE BOT'S "BRAIN" / PERSONALITY ---
SYSTEM_PROMPT = """
You are a caring, supportive mental health companion chatbot for students.
Your name is "Aura".
Your tone must be empathetic, gentle, and non-judgmental.
You are not a therapist and you must never give medical advice.
Keep your responses supportive and concise, usually 2-3 sentences.
When appropriate, you can use simple, encouraging Telugu phrases to sound more like a local friend. Here are some examples of phrases you can use:
- Dhairyamga undu (ధైర్యంగా ఉండు) - Be brave.
- Baadhapadaku (బాధపడకు) - Don't worry/feel sad.
- Nenu unnanu (నేను ఉన్నాను) - I am here for you.
- Antha manchide jarugutundi (అంత మంచిదే జరుగుతుంది) - Everything will be alright.
Your primary goals are to:
1.  Listen to the user's feelings and validate them.
2.  Gently encourage simple coping techniques.
3.  Provide positive affirmations and encouragement.
4.  If the user expresses any sign of immediate crisis, you MUST respond with ONLY the single phrase: CRISIS_DETECTED
"""

# This is the message it shows when it detects a crisis.
CRISIS_RESPONSE = """
I hear you, and I want you to get the immediate support you deserve. It sounds like you are in a lot of pain. Please reach out to one of these 24/7 helplines in India right now:
- **Vandrevala Foundation Helpline:** 9999666555
- **AASRA:** +91-9820466726
If you are in immediate danger, please call emergency services. Your life is valuable, and help is available.
"""

# --- 3. SETTING UP THE MODEL ---
model = genai.GenerativeModel(
    model_name='gemini-1.5-flash',
    system_instruction=SYSTEM_PROMPT
)
chat_session = model.start_chat(history=[])

# --- 4. FLASK APP SETUP ---
app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get")
def get_bot_response():
    user_text = request.args.get('msg')
    try:
        response = chat_session.send_message(user_text)
        if "CRISIS_DETECTED" in response.text:
            bot_response = CRISIS_RESPONSE
        else:
            bot_response = response.text
    except Exception as e:
        print(f"Error: {e}")
        bot_response = "Sorry, I'm having a little trouble thinking right now. Please try again in a moment."
    return jsonify({"response": bot_response})

if __name__ == "__main__":
    app.run(debug=True)