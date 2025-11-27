"""Database models and session management"""

import json
from datetime import datetime
from typing import Dict
from sqlalchemy import create_engine, Column, String, Integer, DateTime, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session

Base = declarative_base()

# Cache for engines and sessionmakers per database path
_engines: Dict[str, any] = {}
_sessionmakers: Dict[str, sessionmaker] = {}


class JobModel(Base):
    """SQLAlchemy model for job persistence"""

    __tablename__ = "jobs"

    job_id = Column(String, primary_key=True)
    topic = Column(String, nullable=False)
    target_word_count = Column(Integer, nullable=False)
    language = Column(String, nullable=False, default="en")
    status = Column(String, nullable=False, default="pending")
    created_at = Column(DateTime, nullable=False, default=datetime.now)
    updated_at = Column(DateTime, nullable=False, default=datetime.now, onupdate=datetime.now)
    error_message = Column(Text, nullable=True)
    progress = Column(Text, nullable=True)  # JSON string
    result = Column(Text, nullable=True)  # JSON string of ArticleOutput


def init_db(db_path: str = "jobs.db"):
    """Initialize database and create tables"""
    if db_path not in _engines:
        engine = create_engine(f"sqlite:///{db_path}", echo=False)
        Base.metadata.create_all(engine)
        _engines[db_path] = engine
        _sessionmakers[db_path] = sessionmaker(bind=engine)
    return _engines[db_path]


def get_db_session(db_path: str = "jobs.db") -> Session:
    """Get database session"""
    init_db(db_path)  # Ensure database is initialized
    SessionLocal = _sessionmakers[db_path]
    return SessionLocal()

