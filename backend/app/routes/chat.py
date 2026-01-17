from fastapi import APIRouter
from app.services.agent import travel_agent

router = APIRouter()

@router.post("/message")
def chat(message: dict):
    return travel_agent.handle_message(message.get("text"))
