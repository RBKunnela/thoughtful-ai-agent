"""
ARIA API Server - FastAPI Backend
Serves the autonomous agent via REST API.
"""

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from pathlib import Path
import uvicorn

from agent import ARIAAgent

# Initialize
app = FastAPI(title="ARIA API", version="1.0.0")
agent = ARIAAgent()

# Static files
STATIC_DIR = Path(__file__).parent / "static"
STATIC_DIR.mkdir(exist_ok=True)

app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    response: str
    confidence: float
    strategy: str


class FeedbackRequest(BaseModel):
    helpful: bool


@app.get("/")
async def root():
    """Serve the main HTML page."""
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Process a chat message."""
    if not request.message.strip():
        raise HTTPException(status_code=400, detail="Empty message")

    result = agent.respond_with_details(request.message)

    return ChatResponse(
        response=result.message,
        confidence=result.confidence,
        strategy=result.reasoning_used
    )


@app.post("/api/feedback")
async def feedback(request: FeedbackRequest):
    """Record user feedback."""
    agent.provide_feedback(helpful=request.helpful)
    return {"status": "recorded"}


@app.post("/api/clear")
async def clear():
    """Clear chat session."""
    agent.reset_session()
    return {"status": "cleared"}


@app.get("/api/stats")
async def stats():
    """Get agent statistics."""
    return agent.get_stats()


if __name__ == "__main__":
    print("\n>>> Starting ARIA Server on http://127.0.0.1:8080")
    uvicorn.run(app, host="127.0.0.1", port=8080)
