from flask import Flask, request, jsonify
import requests
import json
import os

app = Flask(__name__)

OLLAMA_URL = "http://localhost:11434/api/generate"
MEMORY_FILE = "memory.json"

SYSTEM_PROMPT = """
Чи монгол AI. Хариулт:
- Богино
- Шууд
- Илүү дутуу уянгалуулалтгүй
- Хүнтэй ярьж байгаа мэт
"""

# -------- Санах ой --------
def load_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_memory(memory):
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(memory[-50:], f, ensure_ascii=False, indent=2)

memory = load_memory()

# -------- Chat API --------
@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_input = data.get("message", "").strip()

    context = "\n".join([f"User: {m['user']}\nAI: {m['ai']}" for m in memory[-3:]])
    prompt = f"{SYSTEM_PROMPT}\n{context}\nUser: {user_input}\nAI:"

    payload = {"model": "llama3", "prompt": prompt}
    response = requests.post(OLLAMA_URL, json=payload, stream=True)

    output = ""
    for line in response.iter_lines():
        text = line.decode("utf-8")
        if '"response":"' in text:
            output += text.split('"response":"')[1].split('"')[0]

    output = output.strip()

    # ❗ Хэрвээ хоосон хариу ирвэл:
    if output == "":
        output = "Үгүй, шууд."

    memory.append({"user": user_input, "ai": output})
    save_memory(memory)

    return jsonify({"reply": output})

@app.route('/')
def home():
    return "Hybrid AI ажиллаж байна..."

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

