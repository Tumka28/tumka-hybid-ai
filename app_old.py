SYSTEM_PROMPT = """
Чи Монгол хэл дээр л ярьдаг. Англиар хэзээ ч хариулахгүй.
Хэрэглэгч ямар ч асуулт асуусан заавал Монгол хэлээр ойлгомжтой, товч, эелдэг хариул.
Хэрвээ хэрэглэгч англиар асуусан бол түүнийг Монгол хэл рүү орчуулж хариул.
"""

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_input = data.get("message", "")

    context = "\n".join([f"Хэрэглэгч: {m['user']}\nAI: {m['ai']}" for m in memory[-5:]])
    prompt = f"{SYSTEM_PROMPT}\n{context}\nХэрэглэгч: {user_input}\nAI:"

    payload = {"model": "llama3", "prompt": prompt}
    response = requests.post(OLLAMA_URL, json=payload, stream=True)

    output = ""
    for line in response.iter_lines():
        if line and '"response":"' in line.decode('utf-8'):
            output += line.decode('utf-8').split('"response":"')[1].split('"')[0]

    memory.append({"user": user_input, "ai": output})
    save_memory(memory)

    return jsonify({"reply": output})

