"""Voice energy-bill advisor for Twilio ConversationRelay.
Numbers come from a deterministic engine; the LLM only phrases the answer."""
import json, os
from fastapi import FastAPI, WebSocket, Request
from fastapi.responses import Response

app = FastAPI()
PUBLIC_HOST = os.environ.get("PUBLIC_HOST", "localhost:8000")

@app.post("/twiml")
async def twiml(request: Request):
    xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<Response><Connect><ConversationRelay url="wss://{PUBLIC_HOST}/ws"
 welcomeGreeting="Hi, I can estimate your energy bill and subsidy savings. What is your monthly usage in kilowatt hours?"
 interruptible="true" /></Connect></Response>"""
    return Response(xml, media_type="text/xml")

@app.websocket("/ws")
async def ws(sock: WebSocket):
    await sock.accept()
    state = {}
    async for raw in sock.iter_text():
        msg = json.loads(raw)
        if msg["type"] == "prompt":
            reply = answer(msg["voicePrompt"], state)
            await sock.send_text(json.dumps({"type": "text", "token": reply, "last": True}))

def answer(text: str, state: dict) -> str:
    from engine import parse_kwh, bill
    kwh = parse_kwh(text)
    if kwh is None:
        return "Sorry, I did not catch a number. How many kilowatt hours do you use per month?"
    state["kwh"] = kwh
    r = bill(kwh)
    return (f"At {kwh:.0f} kilowatt hours, the estimated bill is {r['total']:.2f} hryvnia on the standard plan. "
            "These are sample tariffs, not official rates.")
