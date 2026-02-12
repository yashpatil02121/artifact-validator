from fastapi import FastAPI
from app.routers import validate

app = FastAPI(title="Artifact Validator API")

app.include_router(validate.router)
