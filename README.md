# Voice Energy-Bill Advisor (Twilio ConversationRelay)

A phone agent that estimates a monthly electricity bill. A unit-tested engine
computes every figure; the voice layer only speaks it. Tariffs are SAMPLE data,
stated aloud on every reply.

## Status (honest)
- Built: ConversationRelay `/twiml` + `/ws` handler, bill engine, 4 passing tests.
- NOT done: no live phone call yet. It is not connected to a Twilio number.

## Demo video
[twilio-voice-demo.mp4](twilio-voice-demo.mp4) (43 s). It is a LOCAL SIMULATION
of the ConversationRelay message flow in a terminal, not a live phone call.
It shows a caller prompt ("about 200 kWh") answered by the engine, the re-prompt
when no number is heard, and the `/twiml` setup output. The `/twiml` greeting on
screen still says "and subsidy savings"; the code has since been corrected to
"estimate your monthly energy bill", because subsidies are not implemented.

## Run
`pip install -r requirements.txt && PUBLIC_HOST=<host> uvicorn server:app`
then point a Twilio number's voice webhook at `https://<host>/twiml`.
Test: `pytest`.

License: MIT.
