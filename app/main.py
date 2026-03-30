from fastapi import FastAPI
from app.database import Base, engine
from app import models
from app.routes.resume import router as resume_router

print("Tables found in metadata:", Base.metadata.tables.keys())

Base.metadata.create_all(bind=engine)

app = FastAPI(title="JD2Resume API")

@app.get("/")
def root():
    return {"message": "JD2Resume API is running"}

app.include_router(resume_router)