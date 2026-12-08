from fastapi import FastAPI

app = FastAPI(
    title = "document rag backend",
    description="api for document ingestion and conversational rag",
    version="1.0.0"
)

@app.get("/")
def home():
    return{
        "message":"backend server is running"
    }

@app.get("/health")
def health_check():
    return{
        "status":"healthy"
    }
