import unittest
from app.services.response_parsers import parse_quiz

class IndentedQuizTests(unittest.TestCase):
    def test_indented_headings_are_parsed(self):
        text = "  Question: Which option?\n A. One\n B. Two\n C. Three\n D. Four\n Answer: B"
        self.assertEqual(parse_quiz(text)[0]["answer"], "B")
        self.assertEqual(parse_quiz(text.replace("D. Four", "D. Ｏｎｅ")), [])
        self.assertEqual(len(parse_quiz(text + "\n" + text.replace("Which", "Ｗｈｉｃｈ"))), 1)
