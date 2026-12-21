import unittest
from pydantic import ValidationError
from app.schemas import ChatRequest

class ChatRequestSchemaTests(unittest.TestCase):
    def test_blank_oversized_or_invalid_inputs_are_rejected(self):
        for values in ({"country":" ", "message":"help"},
                       {"country":"India", "message":" "},
                       {"country":"x"*101, "message":"help"},
                       {"country":"India", "message":"x"*2001}):
            with self.subTest(values=values), self.assertRaises(ValidationError):
                ChatRequest(**values)
        self.assertEqual(ChatRequest(country=" India ",message=" Question ").model_dump(), {"country":"India","message":"Question"})
