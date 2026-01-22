import enum
from sqlalchemy import Column, String, Integer, Enum, JSON
from app.db import Base


class JobStatus(str, enum.Enum):
    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"


class Job(Base):
    __tablename__ = "jobs"

    id = Column(String, primary_key=True, index=True)
    status = Column(Enum(JobStatus), nullable=False)
    operation = Column(String, nullable=False)
    data = Column(JSON, nullable=False)
    result = Column(Integer, nullable=True)