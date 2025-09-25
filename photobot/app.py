from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Photobot Prototype")

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def health():
    return {"status": "ok", "app": "photobot"}

@app.post("/chat")
def chat(req: ChatRequest):
    # TEMP: stubbed response for now
    msg = (req.message or "").lower()
    if "package" in msg:
        return {"reply": "We offer wedding, portrait, corporate and event packages. I can share details and pass you to our team for a custom quote. Would you like to leave your name, email and event date?"}
    if "availability" in msg or "free" in msg:
        return {"reply": "I can’t check live availability here, but I can pass your details to the team to confirm. Could I take your name, email and event date?"}
    return {"reply": "Hi! I'm your photography assistant. Ask me about packages, availability, or bookings."}