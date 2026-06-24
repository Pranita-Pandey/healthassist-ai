from fastapi import APIRouter
from app.services.chatbot_service import get_response

router = APIRouter()


@router.post("/chat")
def chat(question: str):

    return get_response(question)