from fastapi import APIRouter
from .schemas import PredictRequest, PredictResponse
from .model import predict, MODEL_VERSION
from .config import API_VERSION
from .logger import get_logger

log = get_logger()

router = APIRouter()

@router.post("/predict", response_model=PredictResponse)
def predict_endpoint(body: PredictRequest):
    log.info(f"Prediction request: {body.features}")
    result = predict(body.features)
    log.info(f"Prediction result: {result}")
    return PredictResponse(
        prediction=result,
        model_version=MODEL_VERSION,
        api_version=API_VERSION
    )
