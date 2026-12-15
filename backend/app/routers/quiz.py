import logging
from app.schemas import Country
from fastapi import APIRouter, Query, HTTPException, Request
from slowapi import Limiter
from slowapi.util import get_remote_address
from app.services.quiz_service import generate_quiz

logger = logging.getLogger(__name__)

router = APIRouter()
limiter = Limiter(key_func=get_remote_address)

@router.get("/quiz")
@limiter.limit("3/minute")
async def quiz(request: Request, country: Country = Query(...)):
    try:
        logger.info(f"Quiz request for {country}")
        questions = await generate_quiz(country)
        return {"questions": questions}
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in quiz endpoint: {e}")
        raise HTTPException(status_code=500, detail="Quiz service error")