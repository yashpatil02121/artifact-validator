from pydantic import BaseModel
from typing import List

class TitleValidation(BaseModel):
    passed: bool
    reason: str

class INVESTValidation(BaseModel):
    independent: bool
    negotiable: bool
    valuable: bool
    estimable: bool
    small: bool
    testable: bool

class ValidationResponse(BaseModel):
    title_validation: TitleValidation
    invest: INVESTValidation
    vague_terms: List[str]
    score: int
    status: str
