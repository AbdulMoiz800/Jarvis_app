import datetime
import urllib.parse
from flask import Flask, render_template, request, jsonify
from google import genai
from google.genai import types

app = Flask(__name__)

# Replace with your new API key
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        system_instruction="You are Jarvis, a helpful voice assistant. Answer clearly in 2 short sentences without markdown or asterisks."
    ),
)

def process_command(command):
    command = command.lower().strip()
    url_to_open = None

    if "thanks jarvis" in command or "thank you jarvis" in command or command == "thanks":
        reply = "You're welcome!"
    elif "how are you" in command:
        reply = "I am fine, thank you. How can I help you?"
    elif "google" in command:
        reply = "Opening Google"
        url_to_open = "https://google.com"
    elif "youtube" in command:
        reply = "Opening YouTube"
        url_to_open = "https://youtube.com"
    elif "chrome" in command:
        reply = "Opening Chrome"
        url_to_open = "https://google.com"
    elif "instagram" in command:
        reply = "Opening Instagram"
        url_to_open = "https://instagram.com"
    elif "tiktok" in command:
        reply = "Opening TikTok"
        url_to_open = "https://tiktok.com"
    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        reply = f"The time is {current_time}"
    elif "date" in command:
        today = datetime.datetime.now().strftime("%B %d, %Y")
        reply = f"Today's date is {today}"
    elif command.startswith("play"):
        song = command.replace("play", "", 1).strip()
        if song:
            reply = f"Searching YouTube for {song}"
            query = urllib.parse.quote(song)
            url_to_open = f"https://youtube.com{query}"
        else:
            reply = "Please tell me which song to play."
    else:
        try:
            response = chat.send_message(command)
            reply = response.text.replace("*", "").strip()
        except Exception as e:
            print("Gemini Error:", e)
            reply = "Sorry, I couldn't connect to Gemini right now."

    return reply, url_to_open

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    command = data.get("command", "")
    reply, url = process_command(command)
    return jsonify({"reply": reply, "url": url})

if __name__ == "__main__":
    # host="0.0.0.0" allows your phone on the same Wi-Fi to access the app
    app.run(host="0.0.0.0", port=5000, debug=True, use_reloader=False)