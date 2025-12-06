from fastapi import FastAPI
from . import api, health
from .config import API_VERSION


app = FastAPI(
    title="API Previsão",
    version=API_VERSION
)

app.include_router(api.router)
app.include_router(health.router)