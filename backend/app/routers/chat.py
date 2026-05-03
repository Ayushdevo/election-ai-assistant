import logging
from fastapi import APIRouter, HTTPException, Request
from slowapi import Limiter
from slowapi.util import get_remote_address
from pydantic import BaseModel
from app.services.llm_service import get_ai_response

logger = logging.getLogger(__name__)

router = APIRouter()
limiter = Limiter(key_func=get_remote_address)

class ChatRequest(BaseModel):
    message: str
    country: str

@router.post("/chat")
@limiter.limit("5/minute")
async def chat(request: Request, chat_req: ChatRequest):
    try:
        logger.info(f"Chat request for {chat_req.country}: {chat_req.message[:50]}...")
        prompt = f"Answer this question about elections in {chat_req.country}: {chat_req.message}. Provide a short, bullet-point based response."
        response = await get_ai_response(prompt)
        logger.info("Chat response generated")
        return {"response": response}
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in chat endpoint: {e}")
        raise HTTPException(status_code=500, detail="Chat service error")