from fastapi import FastAPI

from app.api import health

app = FastAPI(title="LLM 추리게임")
app.include_router(health.router)
