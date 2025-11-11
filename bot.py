import subprocess

MODEL = "llama3:latest"   # ← энэ бол чиний моделийн яг нэр!

def ollama_chat(system, user, context=""):
    prompt = f"{system}\nКонтекст:\n{context}\n\nХэрэглэгч: {user}\nAI:"
    
    try:
        result = subprocess.run(
            ["ollama", "run", MODEL, "--prompt", prompt],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        output = result.stdout.strip()

        if not output:
            return "⚠️ Ollama хариу өгсөнгүй."

        return output

    except Exception as e:
        return f"⚠️ Алдаа: {str(e)}"

