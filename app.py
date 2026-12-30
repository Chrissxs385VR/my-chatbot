import os
from flask import Flask, jsonify, render_template, request
from openai import OpenAI

app = Flask(__name__)

groq_url = "https://" + "api." + "groq.com" + "/openai/v1"

client = OpenAI(
    base_url=groq_url,
    api_key=os.environ.get("GROQ_API_KEY"),
)

@app.get("/")
def index():
    return render_template("index.html")

@app.post("/api/chat")
def chat():
    data = request.get_json(silent=True) or {}
    messages = data.get("messages", [])
    if not isinstance(messages, list) or not messages:
        return jsonify({"error": "messages array is required"}), 400

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages[-20:],
    )
    return jsonify({"reply": response.choices[0].message.content})

if __name__ == "__main__":
    app.run(debug=True, port=5000)
