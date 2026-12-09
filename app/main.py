from fastapi import FastAPI
from pydantic import BaseModel

from app.routes.document_routes import router as document_router
from app.services.gemini_services  import generate_response
from app.services.redis_service import check_redis_connection
from app.routes.rag_routes import router as rag_router
from app.services.vector_service import initialize_collection
from app.routes.chat_routes import router as chat_router

from app.database import Base, engine
from app import models

# fastapi app
app = FastAPI(
    title = "document rag backend",
    description="api for document ingestion and conversational rag",
    version="1.0.0"
)

# Create database tables
Base.metadata.create_all(bind=engine)

initialize_collection()

app.include_router(document_router)#connecting doc api tp main

app.include_router(rag_router)
app.include_router(chat_router)

#Request schema
class PromptRequest(BaseModel):
    prompt: str

#home endpoint
@app.get("/")
def home():
    return{
        "message":"backend server is running"
    }

#health chcecking point
@app.get("/health")
def health_check():
    return{
        "status":"healthy"
    }

@app.get("/health/redis")
def redis_health():
    status = check_redis_connection()

    return {
        "redis_connected": status
    }

#gemini test endpoint
@app.post("/test-gemini")
def test_gemini(request: PromptRequest):

    answer = generate_response(request.prompt)

    return{
        "question": request.prompt,
        "answer": answer
    }    
