from pydantic import BaseModel
from datetime import datetime

class ResumeGenerateRequest(BaseModel):
    job_description: str
    candidate_name: str
    skills: str
    experience: str
    education: str

class ResumeResponse(BaseModel):
    tailored_resume: str

class ResumeRecordResponse(BaseModel):
    id: int
    candidate_name: str
    job_description: str
    skills: str
    experience: str
    education: str
    tailored_resume: str
    created_at: datetime

    class Config:
        from_attributes = True