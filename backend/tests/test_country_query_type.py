import unittest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from app.schemas import CountryQuery

class CountryQueryTests(unittest.TestCase):
    def test_fastapi_query_uses_country_constraints(self):
        app = FastAPI()
        @app.get("/")
        def read(country: CountryQuery):
            return {"country":country.strip()}
        client = TestClient(app)
        self.assertEqual(client.get("/", params={"country":" India "}).json(), {"country":"India"})
        self.assertEqual(client.get("/", params={"country":" "}).status_code, 422)
        self.assertEqual(client.get("/", params={"country":"x"*101}).status_code, 422)
