import importlib
import os
import sys
import unittest
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

class ProviderLogPrivacyTests(unittest.IsolatedAsyncioTestCase):
    async def test_provider_failure_does_not_log_exception_body(self):
        from fastapi import HTTPException
        class FakeProviderError(Exception):
            pass
        client = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(
            create=AsyncMock(side_effect=FakeProviderError("private visitor input token")))))
        module = SimpleNamespace(AsyncOpenAI=lambda **kw:client,OpenAIError=FakeProviderError)
        with patch.dict(sys.modules,{"openai":module}), patch.dict(os.environ,{"OPENAI_API_KEY":"test-key"}):
            service=importlib.import_module("app.services.llm_service")
            try:
                with self.assertLogs(service.logger,level="ERROR") as records:
                    with self.assertRaises(HTTPException) as caught:
                        await service.get_ai_response("private visitor question")
                self.assertEqual(caught.exception.status_code,503)
                self.assertIn("FakeProviderError",records.output[0])
                self.assertNotIn("private",records.output[0])
            finally:
                sys.modules.pop("app.services.llm_service",None)
