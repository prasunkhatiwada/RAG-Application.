
from app.database import SessionLocal
from app.models import DocumentMetadata
import uuid

db = SessionLocal()

try:
    test_document = DocumentMetadata(
        document_id=str(uuid.uuid4()),
        filename="test_document.pdf",
        file_type="pdf",
        strategy="recursive",
        total_chunks=5
    )

    db.add(test_document)
    db.commit()

    print("Document metadata saved successfully!")

    saved_document = db.query(DocumentMetadata).filter_by(
        filename="test_document.pdf"
    ).first()

    print("Filename:", saved_document.filename)
    print("Document ID:", saved_document.document_id)
    print("File type:", saved_document.file_type)
    print("Chunk strategy:", saved_document.strategy)
    print("Total chunks:", saved_document.total_chunks)

except Exception as e:
    db.rollback()
    print("Error:", e)

finally:
    db.close()
