from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas import ResumeGenerateRequest, ResumeRecordResponse
from app.database import get_db
from app.models import ResumeRecord
from app.services.resume_service import generate_tailored_resume
from app.services.ats_service import analyze_resume

router = APIRouter(prefix="/resume", tags=["Resume"])

@router.get("/test")
def test_resume_route():
    return {"message": "Resume route working"}

@router.post("/generate", response_model=ResumeRecordResponse)
def generate_resume(data: ResumeGenerateRequest, db: Session = Depends(get_db)):
    tailored_resume = generate_tailored_resume(data)

    new_record = ResumeRecord(
        candidate_name=data.candidate_name,
        job_description=data.job_description,
        skills=data.skills,
        experience=data.experience,
        education=data.education,
        tailored_resume=tailored_resume
    )

    db.add(new_record)
    db.commit()
    db.refresh(new_record)

    return new_record

@router.post("/analyze")
def analyze(data: ResumeGenerateRequest):
    from app.services.resume_service import generate_tailored_resume
    
    resume = generate_tailored_resume(data)
    result = analyze_resume(data.job_description, resume)

    return {
        "resume": resume,
        "analysis": result
    }

@router.get("/all", response_model=list[ResumeRecordResponse])
def get_all_resumes(db: Session = Depends(get_db)):
    records = db.query(ResumeRecord).all()
    return records