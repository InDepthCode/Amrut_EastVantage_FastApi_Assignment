from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker

# Setup SQLite Database URL
SQLALCHEMY_DATABASE_URL = "sqlite:///./address_book.db"

# Create the SQLAlchemy engine. 
# check_same_thread is set to False for SQLite to allow multiple threads (e.g. from FastAPI) to interact with the connection
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# Create a sessionmaker to spawn Database sessions
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for the ORM models
Base = declarative_base()

def get_db():
    """
    Dependency function to get a Database session for a request and close it after the request completes.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
