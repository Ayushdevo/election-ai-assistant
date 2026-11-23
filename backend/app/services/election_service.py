import logging
from fastapi import HTTPException
from app.services.llm_service import get_ai_response

logger = logging.getLogger(__name__)

async def get_election_timeline(country: str) -> list[str]:
    try:
        logger.info(f"Generating timeline for {country}")
        prompt = f"Provide a concise timeline of the election process in {country}. List the main steps in bullet points, short and clear."
        response = await get_ai_response(prompt)
        steps = [line.strip('- ').strip() for line in response.split('\n') if line.strip()]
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
        prompt = f"Generate 2-3 multiple choice questions about elections in {country}. Each question should have 4 options (A, B, C, D) and indicate the correct answer. Format: Question: ... Options: A. ... B. ... etc. Answer: A"
        response = await get_ai_response(prompt)
        questions = []
        parts = response.split('\n\n')
        for part in parts[:3]:
            lines = part.split('\n')
            if len(lines) < 6:
                continue
            question = lines[0].replace('Question: ', '')
            options = [line.split('. ', 1)[1] for line in lines[1:5] if len(line.split('. ', 1)) > 1]
            answer = lines[5].split(': ')[1] if len(lines) > 5 else 'A'
            questions.append({
                "question": question,
                "options": options,
                "answer": answer
            })
        logger.info(f"Generated {len(questions)} questions for quiz")
        return questions
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error generating quiz for {country}: {e}")
        raise HTTPException(status_code=500, detail="Failed to generate quiz")