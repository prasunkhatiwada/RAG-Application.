
from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

from app.database import Base


#represents sql table
class DocumentMetadata(Base):

    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)

    document_id = Column(String, unique=True, index=True)

    filename = Column(String, nullable=False)

    file_type = Column(String, nullable=False)

    strategy = Column(String, nullable=False)

    total_chunks = Column(Integer, nullable=False)

    uploaded_at = Column(
        DateTime,
        default=datetime.utcnow
    )
