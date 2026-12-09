
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

from app.config import settings


DATABASE_URL = settings.DATABASE_URL

#connects app to sqllite
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
    if DATABASE_URL.startswith("sqlite")
    else {}
)

#creates dadtabase sessions
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

#Parent class for databse table
Base = declarative_base()


#provides dadtabse connectiosn to api endpoints
def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
