from fastapi import APIRouter
from app.services.bio_service import analyze_dna

router = APIRouter()


@router.post("/analyze-sequence")
def analyze(sequence: str):
    return analyze_dna(sequence)