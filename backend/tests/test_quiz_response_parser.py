import unittest
from app.services.response_parsers import parse_quiz


class QuizResponseParserTest(unittest.TestCase):
    valid='Question: Which option?\nA. One\nB. Two\nC. Three\nD. Four\nAnswer: B\n'

    def test_ambiguous_answer_and_duplicate_options_are_rejected(self):
        self.assertEqual(parse_quiz(self.valid+'Answer: A\n'),[])
        self.assertEqual(parse_quiz(self.valid.replace('D. Four','D. one')),[])
        self.assertEqual(parse_quiz(self.valid.replace('Answer: B','Answer: A or B')),[])

    def test_valid_unique_questions_are_preserved(self):
        self.assertEqual(parse_quiz(self.valid+self.valid),[{'question':'Which option?','options':['One','Two','Three','Four'],'answer':'B'}])
