from fastapi import APIRouter
from .config import API_VERSION


router = APIRouter()

@router.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "prediction-api",
        "version": API_VERSION
    }