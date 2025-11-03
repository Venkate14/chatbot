from flask import Flask, request, jsonify
from flask_cors import CORS
import google.generativeai as genai
import os

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Use environment variable or put API key here
API_KEY = os.environ.get("GOOGLE_API_KEY") or "AIzaSyCmmdcZDFbbt9RsZCn7qO4hTWoqNyKLOlk"

genai.configure(api_key=API_KEY)

model_name = "models/gemini-2.5-flash"
model = genai.GenerativeModel(model_name)
chat = model.start_chat(history=[])

@app.route("/chat", methods=["POST"])
def chat_endpoint():
    user_input = request.json.get("message")
    try:
        response_chunks = chat.send_message(user_input, stream=True)
        reply = ""
        for chunk in response_chunks:
            if isinstance(chunk, dict):
                reply += chunk.get("text", "")
            else:
                reply += getattr(chunk, "text", "")
        return jsonify({"reply": reply})
    except Exception as e:
        return jsonify({"reply": "Error: " + str(e)})

if __name__ == "__main__":
    app.run(debug=True)
