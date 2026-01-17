# app/services/agent.py
from app.models.travel_state import TravelState
from app.llm.ollama import call_llm
import json

state = TravelState()

INTENT_PROMPT = """
You are a travel assistant.
Classify the user message into one intent:
- GREETING
- PROVIDE_INFO
- MODIFY_INFO
- SHOW_SUMMARY
- RESTART
- GOODBYE

If the user provides ANY travel-related details
(cities, dates, travel mode, stay, food),
classify it as PROVIDE_INFO even if they did not greet.

Return only the intent.
Message: {message}
"""

EXTRACT_PROMPT = """
Extract travel details from the text.
Return JSON with only detected fields.

Fields:
start_city, start_location,
destination_city, destination_location,
start_datetime, number_of_days,
travel_mode,
stay_mode,
food_preferences,
local_transport_mode

Text: {message}
"""

import json

def extract_json_from_text(text: str) -> dict:
    try:
        start = text.index("{")
        end = text.rindex("}") + 1
        json_str = text[start:end]
        return json.loads(json_str)
    except Exception:
        return {}

class TravelAgent:

    def handle_message(self, message: str):
        global state

        intent = call_llm(INTENT_PROMPT.format(message=message)).strip()

        if intent == "GREETING":
            state.greeting_done = True
            return {"reply": "Hi 👋 Let us plan your trip. Tell me your travel requirements in your own words."}

        if intent == "RESTART":
            state = TravelState()
            return {"reply": "All set ✨ Let us start fresh. Say Hi to begin."}

        if intent == "SHOW_SUMMARY":
            return {"reply": self.summary()}

        if intent == "GOODBYE":
            return {"reply": self.summary() + "\n\nGood bye 👋"}

        if intent in ["PROVIDE_INFO", "MODIFY_INFO"]:
            state.greeting_done = True   # 👈 AUTO-START
            extracted = call_llm(EXTRACT_PROMPT.format(message=message))
            data = extract_json_from_text(extracted)
            if not data:
                return {
                    "reply": "I got part of that, but could you rephrase the travel details more clearly?"
                }

            for k, v in data.items():
                setattr(state, k, v)

            missing = self.missing_fields()
            if missing:
                return {"reply": f"I still need: {', '.join(missing)}"}
            else:
                self.calculate_budget()
                return {"reply": self.summary()}

        return {"reply": "Please say Hi to start 😊"}

    def missing_fields(self):
        required = [
            "start_city", "destination_city",
            "start_datetime", "number_of_days",
            "travel_mode", "stay_mode"
        ]
        return [f for f in required if getattr(state, f) is None]

    def calculate_budget(self):
        base = 5000
        if state.travel_mode == "Air":
            base += 15000
        if state.stay_mode == "Hotel":
            base += 8000
        state.estimated_budget = base

    def summary(self):
        return f"""
    
Trip Summary 🧾
From: {state.start_city}
To: {state.destination_city}
Start: {state.start_datetime}
Days: {state.number_of_days}
Travel Mode: {state.travel_mode}
Stay: {state.stay_mode}
Estimated Budget: ₹{state.estimated_budget}
"""

travel_agent = TravelAgent()
