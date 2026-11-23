import logging
from fastapi import HTTPException
from openai import AsyncOpenAI, OpenAIError
from app.config import settings

logger = logging.getLogger(__name__)

client = AsyncOpenAI(api_key=settings.openai_api_key, timeout=30.0)

async def get_ai_response(prompt: str) -> str:
    try:
        logger.info(f"Sending prompt to OpenAI: {prompt[:100]}...")
        response = await client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=300,
        )
        content = response.choices[0].message.content if response.choices else None
        if not content or not content.strip():
            raise HTTPException(status_code=502, detail="AI service returned no answer")
        result = content.strip()
        logger.info("Received response from OpenAI")
        return result
    except HTTPException:
        raise
    except OpenAIError as e:
        logger.error(f"OpenAI API error: {e}")
        raise HTTPException(status_code=503, detail="AI service unavailable")
    except Exception as e:
        logger.error(f"Unexpected error in get_ai_response: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")