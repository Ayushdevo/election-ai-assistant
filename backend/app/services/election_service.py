import logging
from fastapi import HTTPException
from app.services.llm_service import get_ai_response
from app.services.response_parsers import parse_timeline, parse_quiz

logger = logging.getLogger(__name__)

async def get_election_timeline(country: str) -> list[str]:
    try:
        logger.info(f"Generating timeline for {country}")
        prompt = f"Provide a concise timeline of the election process in {country}. List the main steps in bullet points, short and clear."
        response = await get_ai_response(prompt)
        steps = parse_timeline(response)
        if not steps:
            raise HTTPException(status_code=502, detail="AI service returned no timeline steps")
        logger.info(f"Generated {len(steps)} steps for timeline")
        return steps
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error generating timeline for {country}: {e}")
        raise HTTPException(status_code=500, detail="Failed to generate timeline")

async def get_election_quiz(country: str) -> list[dict]:
    try:
        logger.info(f"Generating quiz for {country}")
        prompt = f"Generate 2-3 multiple choice questions about elections in {country}. Each question should have 4 options (A, B, C, D) and indicate the correct answer. Put each Question:, A., B., C., D., and Answer: field on its own line and start each question with Question:."
        response = await get_ai_response(prompt)
        questions = parse_quiz(response)
        if not questions:
            raise HTTPException(status_code=502, detail="AI service returned no complete quiz questions")
        logger.info(f"Generated {len(questions)} questions for quiz")
        return questions
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error generating quiz for {country}: {e}")
        raise HTTPException(status_code=500, detail="Failed to generate quiz")