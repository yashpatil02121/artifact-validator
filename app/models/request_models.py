from pydantic import BaseModel
from typing import Literal

class ValidationRequest(BaseModel):
    artifact_type: Literal["user_story", "adr"]
    text: str

# class ValidationRequest(BaseModel):
#     artifact_type: Literal["user_story", "adr"]
#     payload: dict
