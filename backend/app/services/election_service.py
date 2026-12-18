import logging
import re
from fastapi import HTTPException
from app.services.llm_service import get_ai_response

logger = logging.getLogger(__name__)

async def get_election_timeline(country: str) -> list[str]:
    try:
        logger.info(f"Generating timeline for {country}")
        prompt = f"Provide a concise timeline of the election process in {country}. List the main steps in bullet points, short and clear."
        response = await get_ai_response(prompt)
        steps = []
        for line in response.splitlines():
            # Leave normal hyphenated text intact and remove only leading list markers.
            step = re.sub(r"^\s*(?:[-*•]|\d+[.)])(?:\s+|$)", "", line).strip()
            if step:
                steps.append(step)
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
        questions = []
        for part in re.split(r"(?im)^[ \t]*Question:[ \t]*", response)[1:]:
            question = part.splitlines()[0].strip() if part else ""
            options = re.findall(r"(?im)^[ \t]*([A-D])\.[ \t]+(\S[^\r\n]*)", part)
            answer_fields = re.findall(r"(?im)^[ \t]*Answer:[ \t]*([^\r\n]*)", part)
            answer = re.fullmatch(r"([A-D])\.?", answer_fields[0].strip(), re.IGNORECASE) if len(answer_fields) == 1 else None
            if not question or [letter.upper() for letter, _ in options] != list("ABCD") or not answer:
                continue
            questions.append({
                "question": question,
                "options": [option.strip() for _, option in options],
                "answer": answer.group(1).upper(),
            })
            if len(questions) == 3:
                break
        if not questions:
            raise HTTPException(status_code=502, detail="AI service returned no complete quiz questions")
        logger.info(f"Generated {len(questions)} questions for quiz")
        return questions
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error generating quiz for {country}: {e}")
        raise HTTPException(status_code=500, detail="Failed to generate quiz")