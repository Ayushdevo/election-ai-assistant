import logging
from fastapi import HTTPException
from openai import AsyncOpenAI, OpenAIError
from app.config import settings
from app.services.response_parsers import extract_complete_answer

logger = logging.getLogger(__name__)

client = AsyncOpenAI(api_key=settings.openai_api_key, timeout=30.0)

async def get_ai_response(prompt: str) -> str:
    try:
        logger.info("Sending election request to OpenAI")
        response = await client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=300,
        )
        try:
            result = extract_complete_answer(response)
        except ValueError as exc:
            raise HTTPException(status_code=502, detail=str(exc)) from exc
        logger.info("Received response from OpenAI")
        return result
    except HTTPException:
        raise
    except OpenAIError as e:
        logger.error("OpenAI API error: %s", type(e).__name__)
        raise HTTPException(status_code=503, detail="AI service unavailable")
    except Exception as e:
        logger.error("Unexpected error in get_ai_response: %s", type(e).__name__)
        raise HTTPException(status_code=500, detail="Internal server error")