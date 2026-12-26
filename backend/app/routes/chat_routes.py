from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from backend.app.services.rag_service import ask_document

router = APIRouter(prefix="/chat", tags=["Chat"])


class ChatRequest(BaseModel):
    question: str


@router.post("/ask")
def chat_with_document(request: ChatRequest):
    try:
        result = ask_document(request.question)

        return {
            "question": request.question,
            "answer": result["answer"],
            "sources": result["sources"]
        }

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))