
from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    Date,
    Time
)
from datetime import datetime

from app.database import Base


# Document metadata table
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


# Interview booking table
class InterviewBooking(Base):

    __tablename__ = "interview_bookings"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, nullable=False)

    email = Column(String, nullable=False, index=True)

    interview_date = Column(Date, nullable=False)

    interview_time = Column(Time, nullable=False)

    status = Column(String, default="confirmed")

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )
