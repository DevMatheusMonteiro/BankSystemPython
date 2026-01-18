from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.models.sqlite.settings.base import Base

def create_in_memory_db():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    session = sessionmaker(bind=engine)
    return session()
