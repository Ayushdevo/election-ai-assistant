import unittest
from types import SimpleNamespace
from app.services.response_parsers import extract_complete_answer

def completion(reason, content):
    return SimpleNamespace(choices=[SimpleNamespace(finish_reason=reason,message=SimpleNamespace(content=content))])

class ProviderCompletionTests(unittest.TestCase):
    def test_only_complete_nonblank_text_accepted(self):
        self.assertEqual(extract_complete_answer(completion("stop"," Answer ")), "Answer")
        for reason in ("length","content_filter","tool_calls",None):
            with self.assertRaisesRegex(ValueError,"incomplete"):
                extract_complete_answer(completion(reason,"partial response"))
        for content in (None,[],{}, " "):
            with self.assertRaisesRegex(ValueError,"no answer"):
                extract_complete_answer(completion("stop",content))
        with self.assertRaisesRegex(ValueError,"no answer"):
            extract_complete_answer(SimpleNamespace(choices=[]))
