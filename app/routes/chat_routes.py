
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.services.rag_service import answer_question
from app.services.memory import clear_history, get_history


router = APIRouter(
    prefix="/chat",
    tags=["RAG Question Answering"]
)


class QuestionRequest(BaseModel):
    question: str
    session_id: str


@router.post("/ask")
def ask_question(request: QuestionRequest):

    try:
        return answer_question(
            request.question,
            request.session_id
        )

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Failed to process question"
        )


@router.get("/history/{session_id}")
def chat_history(session_id: str):

    return {
        "session_id": session_id,
        "history": get_history(session_id)
    }


@router.delete("/history/{session_id}")
def delete_chat_history(session_id: str):

    clear_history(session_id)

    return {
        "message": "Conversation history cleared"
    }
