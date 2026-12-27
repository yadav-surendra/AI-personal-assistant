from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from backend.llm.model_provider import LocalLLM

app = FastAPI(
    title="HILT API",
    description="Privacy-first Personal AI Assistant",
    version="0.1.0"
)

llm = LocalLLM()


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {
        "message": "Welcome to HILT",
        "status": "running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "model": llm.model
    }


@app.post("/chat")
def chat(request: ChatRequest):

    try:
        response = llm.generate_response(
            request.message
        )

        return {
            "success": True,
            "response": response
        }

    except Exception as e:
        raise HTTPException(
            status_code=503,
            detail=f"Local model error: {str(e)}"
        )
