import logging
from fastapi import APIRouter, Query, HTTPException, Request
from slowapi import Limiter
from slowapi.util import get_remote_address
from app.services.election_service import get_election_timeline
from app.schemas import CountryQuery

logger = logging.getLogger(__name__)

router = APIRouter()
limiter = Limiter(key_func=get_remote_address)

@router.get("/timeline")
@limiter.limit("3/minute")
async def timeline(request: Request, country: CountryQuery):
    try:
        country = country.strip()
        logger.info("Received timeline request")
        steps = await get_election_timeline(country)
        return {"steps": steps}
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in timeline endpoint: {e}")
        raise HTTPException(status_code=500, detail="Timeline service error")