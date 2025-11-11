from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.staticfiles import StaticFiles

from bot import ollama_chat
from retriever import query
from utils import add_docs

app = FastAPI(title="Hybrid AI")

# System prompt
system_prompt = """
Чи инженер логик дээр тулгуурлаж, шаталсан, ойлгомжтой тайлбар өгдөг Монгол AI.
"""

# Input models
class ChatInput(BaseModel):
    message: str

class IngestInput(BaseModel):
    text: str

@app.post("/chat")
def chat(input: ChatInput):
    retrieved = query(input.message, k=5)
    context = "\n".join([d["doc"] for d in retrieved]) if retrieved else ""
    answer = ollama_chat(system_prompt, input.message, context)
    return {"answer": answer}

@app.post("/ingest")
def ingest(data: IngestInput):
    add_docs([data.text])
    return {"status": "ok"}

# UI is served at /ui
app.mount("/ui", StaticFiles(directory="web", html=True), name="web")

