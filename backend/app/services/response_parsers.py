"""Deterministic parsing helpers for election education provider output."""
import re
from unicodedata import normalize


def extract_complete_answer(response) -> str:
    choices = getattr(response, "choices", None)
    if not isinstance(choices, (list, tuple)) or not choices:
        raise ValueError("AI service returned no answer")
    choice = choices[0]
    if getattr(choice, "finish_reason", None) != "stop":
        raise ValueError("AI service returned an incomplete answer")
    content = getattr(getattr(choice, "message", None), "content", None)
    if not isinstance(content, str) or not content.strip():
        raise ValueError("AI service returned no answer")
    return content.strip()


def parse_timeline(response: str) -> list[str]:
    steps = []
    for line in response.splitlines():
        text = re.sub(r"^\s*(?:[-*•]+|\d+[.)])(?:\s+|$)", "", line).strip()
        if text:
            steps.append(text)
    return steps


def parse_quiz(response: str) -> list[dict]:
    questions, seen = [], set()
    for part in re.split(r"(?im)^[ \t]*Question:[ \t]*", response)[1:]:
        question = part.splitlines()[0].strip() if part else ""
        options = re.findall(r"(?im)^[ \t]*([A-D])\.[ \t]+(\S[^\r\n]*)", part)
        answer_fields = re.findall(r"(?im)^[ \t]*Answer:[ \t]*(.*)$", part)
        if not question or [letter.upper() for letter, _ in options] != list("ABCD") or len(answer_fields) != 1:
            continue
        answer = re.fullmatch(r"([A-D])\.?", answer_fields[0].strip(), re.I)
        choices = [option.strip() for _, option in options]
        normalized = {" ".join(normalize("NFKC", choice).split()).casefold() for choice in choices}
        key = " ".join(normalize("NFKC", question).split()).casefold()
        if not answer or len(normalized) != 4 or key in seen:
            continue
        seen.add(key)
        questions.append({"question": question, "options": choices, "answer": answer.group(1).upper()})
        if len(questions) == 3:
            break
    return questions
