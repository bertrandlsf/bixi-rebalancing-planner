"""Service settings, read from environment variables."""

from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # The pattern refuses "*": opening the API to every site by mistake must be impossible.
    allowed_origin: str = Field(default="http://localhost:5173", pattern=r"^https?://[^/*\s]+$")
