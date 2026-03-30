from sqlalchemy import Column, Integer, Text, DateTime
from sqlalchemy.sql import func
from app.database import Base

class ResumeRecord(Base):
    __tablename__ = "resume_records"

    id = Column(Integer, primary_key=True, index=True)
    candidate_name = Column(Text, nullable=False)
    job_description = Column(Text, nullable=False)
    skills = Column(Text, nullable=False)
    experience = Column(Text, nullable=False)
    education = Column(Text, nullable=False)
    tailored_resume = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())