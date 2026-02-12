from fastapi import APIRouter
from app.models.request_models import ValidationRequest
from app.models.response_models import ValidationResponse
from app.services.validation_engine import validate_artifact

router = APIRouter()

@router.post("/validate", response_model=ValidationResponse)
def validate(request: ValidationRequest):
    return validate_artifact(request.artifact_type, request.text)
