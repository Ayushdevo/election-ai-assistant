from app.services.election_service import get_election_quiz

async def generate_quiz(country: str) -> list[dict]:
    return await get_election_quiz(country)