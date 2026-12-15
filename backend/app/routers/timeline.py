import logging
from app.schemas import Country
from fastapi import APIRouter, Query, HTTPException, Request
from slowapi import Limiter
from slowapi.util import get_remote_address
from app.services.election_service import get_election_timeline

logger = logging.getLogger(__name__)

router = APIRouter()
limiter = Limiter(key_func=get_remote_address)

@router.get("/timeline")
@limiter.limit("3/minute")
async def timeline(request: Request, country: Country = Query(...)):
    try:
        logger.info(f"Timeline request for {country}")
        steps = await get_election_timeline(country)
        return {"steps": steps}
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in timeline endpoint: {e}")
        raise HTTPException(status_code=500, detail="Timeline service error")