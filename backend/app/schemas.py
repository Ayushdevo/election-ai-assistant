"""Shared validation for the countries supported by the client."""
from typing import Annotated, Literal
from pydantic import BaseModel, StringConstraints

Country = Literal["India", "USA", "UK"]
Message = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=4000)]

class ChatRequest(BaseModel):
    message: Message
    country: Country
