import logging
from fastapi import APIRouter, Query, HTTPException, Request
from slowapi import Limiter
from slowapi.util import get_remote_address
from app.services.quiz_service import generate_quiz
from app.schemas import CountryQuery

logger = logging.getLogger(__name__)

router = APIRouter()
limiter = Limiter(key_func=get_remote_address)

@router.get("/quiz")
@limiter.limit("3/minute")
async def quiz(request: Request, country: CountryQuery):
    try:
        country = country.strip()
        logger.info("Received quiz request")
        questions = await generate_quiz(country)
        return {"questions": questions}
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in quiz endpoint: {e}")
        raise HTTPException(status_code=500, detail="Quiz service error")