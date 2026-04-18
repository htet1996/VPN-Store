from sqlalchemy import create_engine
from database.models import Base
from config import DATABASE_URL

def init_database():
    """Initialize database - create all tables"""
    engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {})
    Base.metadata.create_all(engine)
    print("✅ Database initialized successfully!")
    return engine

def get_engine():
    """Get database engine"""
    return create_engine(DATABASE_URL, connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {})

if __name__ == "__main__":
    init_database()