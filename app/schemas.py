from pydantic import BaseModel, field_validator
from typing import Optional, List

class PredictRequest(BaseModel):
    features: List[float]
    meta: Optional[dict] = None

    @field_validator("features")
    def validate_features(cls, v):
        if len(v) != 6:
            raise ValueError("A liista 'features' deve conter exatamente 6 valores.")
        return v


class PredictResponse(BaseModel):
    prediction: float
    model_version: str
    api_version: str