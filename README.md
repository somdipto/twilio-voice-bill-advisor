# Voice Energy-Bill Advisor (Twilio ConversationRelay)

A phone agent that estimates a monthly electricity bill. A unit-tested engine
computes every figure; the voice layer only speaks it. Tariffs are SAMPLE data,
stated aloud on every call.

Status: scaffold. Not yet connected to a Twilio number; no live-call claims.

Run: `pip install -r requirements.txt && PUBLIC_HOST=<host> uvicorn server:app`
and point a Twilio number's voice webhook at `https://<host>/twiml`.
Test: `pytest`.
