from app.schemas import ResumeGenerateRequest
from app.services.llm_service import generate_resume_with_llm

def build_resume_prompt(data: ResumeGenerateRequest) -> str:
    return f"""
You are an expert ATS resume writer.

Create a professional tailored resume for the candidate based on the job description.

Candidate Name:
{data.candidate_name}

Skills:
{data.skills}

Experience:
{data.experience}

Education:
{data.education}

Job Description:
{data.job_description}

Instructions:
1. Write a strong professional summary
2. Rewrite experience to match the job description
3. Use clear ATS-friendly keywords
4. Make the wording professional and concise
5. Include skills section
6. Focus on impact, achievements, and relevance
7. Output in plain structured text
"""
    
def generate_tailored_resume(data: ResumeGenerateRequest) -> str:
    prompt = build_resume_prompt(data)
    return generate_resume_with_llm(prompt)