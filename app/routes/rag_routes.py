
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.services.embedding_services import generate_query_embedding
from app.services.vector_service import search_vectors
from app.services.gemini_services import generate_response
from app.config import settings

router = APIRouter(
    prefix="/rag",
    tags=["RAG Question Answering"]
)


class QuestionRequest(BaseModel):
    question: str


@router.post("/ask")
def ask_question(request: QuestionRequest):

    try:
        question = request.question.strip()

        if not question:
            raise HTTPException(
                status_code=400,
                detail="Question cannot be empty"
            )

        # Step 1: Generate query embedding
        query_embedding = generate_query_embedding(question)

        # Step 2: Retrieve relevant chunks
        retrieved_chunks = search_vectors(
            query_embedding,
            top_k=settings.TOP_K
        )

        if not retrieved_chunks:
            return {
                "question": question,
                "answer": "No relevant documents found.",
                "sources": []
            }

        # Step 3: Build context
        context = "\n\n".join(
            chunk["text"] for chunk in retrieved_chunks
        )

        # Step 4: Create prompt
        prompt = f"""
        You are a helpful document-based assistant.

        Answer the question using ONLY the provided context.
        If the answer is not available in the context,
        clearly say that you don't know.

        Context:
        {context}

        Question:
        {question}

        Answer:
        """

        # Step 5: Generate answer using Gemini
        answer = generate_response(prompt)

        return {
            "question": question,
            "answer": answer,
            "sources": retrieved_chunks
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
