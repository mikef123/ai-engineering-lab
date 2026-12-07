from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.config import settings
from app.services.llm_service import generate_estimation

router = APIRouter()


class EstimationRequest(BaseModel):
    transcription: str = Field(min_length=1)


class EstimationResponse(BaseModel):
    estimation: str
    model: str
    provider: str


@router.post("/estimate", response_model=EstimationResponse)
def estimate(request: EstimationRequest):
    try:
        text = generate_estimation(request.transcription)
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Error llamando al LLM: {e}")

    return EstimationResponse(
        estimation=text,
        model=settings.llm_model,
        provider=settings.llm_provider,
    )