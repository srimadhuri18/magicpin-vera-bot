from fastapi import FastAPI

from app.api.health import router as health_router
from app.api.metadata import router as metadata_router
from app.api.context import router as context_router
from app.api.debug import router as debug_router
from app.api.test_ai import router as test_ai_router
from app.api.tick import router as tick_router
from app.api.reply import router as reply_router

app = FastAPI(
    title="Magicpin Vera Bot",
    version="1.0.0"
)

app.include_router(health_router)
app.include_router(metadata_router)
app.include_router(context_router)
app.include_router(debug_router)
app.include_router(test_ai_router)
app.include_router(tick_router)
app.include_router(reply_router)

@app.get("/")
def home():
    return {
        "message": "Magicpin Vera Bot is running"
    }