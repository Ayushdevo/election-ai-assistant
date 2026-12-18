import os
import unittest
from unittest.mock import AsyncMock, patch

from fastapi import HTTPException

os.environ.setdefault("OPENAI_API_KEY", "unit-test-only")
from app.services import election_service


QUESTION = "Question: Which option?\nA. One\nB. Two\nC. Three\nD. Four\n"


class ElectionServiceTests(unittest.IsolatedAsyncioTestCase):
    async def test_conflicting_answers_cannot_be_presented_as_a_valid_quiz(self):
        for response in (QUESTION + "Answer: A\nAnswer: B", QUESTION + "Answer: A\nAnswer: unknown"):
            with patch.object(election_service, "get_ai_response", AsyncMock(return_value=response)):
                with self.assertRaises(HTTPException) as raised:
                    await election_service.get_election_quiz("India")
                self.assertEqual(raised.exception.status_code, 502)

    async def test_valid_quiz_preserves_the_single_answer(self):
        with patch.object(election_service, "get_ai_response", AsyncMock(return_value=QUESTION + "Answer: b.")):
            quiz = await election_service.get_election_quiz("India")
        self.assertEqual(quiz[0]["answer"], "B")
        self.assertEqual(quiz[0]["options"], ["One", "Two", "Three", "Four"])

    async def test_timeline_filters_empty_markers_and_avoids_duplicate_numbering(self):
        with patch.object(election_service, "get_ai_response", AsyncMock(return_value="-\n*\n• Register\n2. Vote\n- Count votes")):
            steps = await election_service.get_election_timeline("India")
        self.assertEqual(steps, ["Register", "Vote", "Count votes"])

    async def test_timeline_rejects_a_response_without_steps(self):
        with patch.object(election_service, "get_ai_response", AsyncMock(return_value="-\n*\n1.")):
            with self.assertRaises(HTTPException) as raised:
                await election_service.get_election_timeline("India")
            self.assertEqual(raised.exception.status_code, 502)
