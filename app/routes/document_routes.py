
import os
import uuid

from fastapi import APIRouter, UploadFile, File, Form, HTTPException

from app.services.document_service import extract_text
from app.services.chunking_service import chunk_document
from app.services.embedding_services import generate_embeddings
from app.services.vector_service import store_vectors

from app.database import SessionLocal, Base, engine
from app.models import DocumentMetadata


# Create SQL table automatically
Base.metadata.create_all(bind=engine)

router = APIRouter(
    prefix="/documents",
    tags=["Document Ingestion"]
)

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    strategy: str = Form("recursive")
):

    if strategy not in ["fixed", "recursive"]:
        raise HTTPException(
            status_code=400,
            detail="Invalid chunking strategy"
        )

    extension = os.path.splitext(file.filename)[1].lower()

    if extension not in [".pdf", ".txt"]:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and TXT files are supported"
        )

    document_id = str(uuid.uuid4())

    file_path = os.path.join(
        UPLOAD_DIR,
        document_id + extension
    )

    db = None

    try:
        content = await file.read()

        if not content:
            raise HTTPException(
                status_code=400,
                detail="Uploaded file is empty"
            )

        if len(content) > 10 * 1024 * 1024:
            raise HTTPException(
                status_code=413,
                detail="File exceeds 10 MB limit"
            )

        with open(file_path, "wb") as f:
            f.write(content)

        text = extract_text(file_path, extension)

        if not text.strip():
            raise HTTPException(
                status_code=400,
                detail="No text could be extracted"
            )

        chunks = chunk_document(text, strategy)

        embeddings = generate_embeddings(chunks)

        store_vectors(
            chunks,
            embeddings,
            document_id
        )

        # Save document metadata in SQLite
        db = SessionLocal()

        metadata = DocumentMetadata(
            document_id=document_id,
            filename=file.filename,
            file_type=extension.replace(".", ""),
            strategy=strategy,
            total_chunks=len(chunks)
        )

        db.add(metadata)
        db.commit()

        return {
            "message": "Document uploaded successfully",
            "document_id": document_id,
            "filename": file.filename,
            "strategy": strategy,
            "total_chunks": len(chunks)
        }

    except HTTPException:
        if db:
            db.rollback()
        raise

    except Exception as e:
        if db:
            db.rollback()

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

    finally:
        if db:
            db.close()

        await file.close()
