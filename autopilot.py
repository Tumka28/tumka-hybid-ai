import speech_recognition as sr
from playsound import playsound
import os
import time

from retriever import query
from utils import add_docs
from bot import ollama_chat  # бидний AI чат функц

system_prompt = """
Та бол Түмэнжаргалд туслах хувийн AI.
Зөөлөн, ойлгомжтой, Монгол хэл дээр ярь.
"""

def speak(text):
    import torch
    import soundfile as sf

    device = torch.device('cpu')
    model = torch.hub.load('snakers4/silero-models', 'silero_tts', language='mn', speaker='aidar')

    audio = model.apply_tts(text=text, speaker='aidar', sample_rate=48000)

    filename = "voice.wav"
    sf.write(filename, audio, 48000)
    playsound(filename)
    os.remove(filename)

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Сонсож байна...")
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio, language="mn-MN")
        print("👤 Та:", text)
        return text
    except:
        print("🤔 Дахин хэлнэ үү...")
        return None

def ai_reply(user_text):
    retrieved = query(user_text)            # list[str]
    context = "\n".join(retrieved) if retrieved else ""
    
    answer = ollama_chat(system_prompt, user_text, context)
    print("🤖 AI:", answer)
    speak(answer)
    return answer

def save_memory(text):
    add_docs([text])

print("🟢 Автопилот дуут горим эхэллээ (дуугаараа ярьж болно). CTRL + C дарж зогсооно.\n")

while True:
    user_text = listen()
    if not user_text:
        continue

    answer = ai_reply(user_text)
    save_memory(user_text + " → " + answer)

    time.sleep(1)

