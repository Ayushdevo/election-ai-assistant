'''Validate bounded election education request payloads.'''
from typing import Annotated
from fastapi import Query
from pydantic import BaseModel, Field, field_validator

MAX_COUNTRY_LENGTH = 100
MAX_MESSAGE_LENGTH = 2000
CountryQuery = Annotated[str, Query(min_length=1, max_length=MAX_COUNTRY_LENGTH, pattern=r"\S")]


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=MAX_MESSAGE_LENGTH)
    country: str = Field(min_length=1, max_length=MAX_COUNTRY_LENGTH)

    @field_validator("country", "message")
    @classmethod
    def nonblank(cls, value):
        value = value.strip()
        if not value:
            raise ValueError("must contain non-whitespace text")
        return value
