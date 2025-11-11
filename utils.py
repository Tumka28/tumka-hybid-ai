import json
import os

MEMORY_FILE = "memory.json"

def load_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_memory(data):
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

# 🔍 Санах ойгоос хайлт хийх үндсэн функц
def search_docs(text, k=5):
    data = load_memory()
    results = [d for d in data if text.lower() in d.lower()]
    return results[-k:] if results else []

# ➕ Шинэ өгөгдөл нэмэх
def add_docs(text_list):
    data = load_memory()
    data.extend(text_list)
    save_memory(data)

