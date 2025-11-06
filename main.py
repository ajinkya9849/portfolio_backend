from fastapi import FastAPI, Depends
from pydantic import BaseModel
from pyngrok import ngrok
from sqlalchemy.orm import Session
import json
from pathlib import Path

from .database import Base, engine, SessionLocal
from .models import ContactSubmission

app = FastAPI()
 
# Sample data
about_data = {
    "name": "Ajinkya Wagh",
    "bio": "Python, FastAPI, Django, AI, Data Analysis, Frontend (HTML, CSS, JS, Angular), MySQL, Power BI Developer",
    "image": "path_to_image.jpg"
}

skills_data = [
    {"category": "Backend", "skills": ["Python", "FastAPI", "Django", "Flask"]},
    {"category": "Frontend", "skills": ["HTML", "CSS", "JavaScript", "Angular"]},
    {"category": "AI/ML", "skills": ["Transformers", "Power BI"]},
    {"category": "Database", "skills": ["MySQL", "SQLite", "PostgreSQL"]},
    {"category": "Other", "skills": ["API integration", "Automation", "Chatbots", "Qdrant/Vector DB"]}
]

projects_data = [
    {"name": "FastAPI Team EOD Tracker", "description": "AI-powered daily task tracker", "tech_stack": ["FastAPI", "Qdrant", "AI"]},
    {"name": "Outlook/Gmail AI Spam Detector", "description": "Email spam classification using AI", "tech_stack": ["Python", "AI", "Email API"]},
    {"name": "AI Shopping Agent", "description": "AI assistant for online shopping", "tech_stack": ["Python", "AI", "Web Scraping"]},
    {"name": "F.R.I.D.Y Personal Assistant", "description": "Voice-controlled personal assistant", "tech_stack": ["Python", "Speech Recognition", "AI"]},
    {"name": "School Management System", "description": "API-based school management system", "tech_stack": ["FastAPI", "PostgreSQL", "Django"]}
]

achievements_data = [
    {"title": "AI Project Deployment", "year": 2025},
    {"title": "Team Task Tracker Launch", "year": 2025},
    {"title": "Voice Assistant Development", "year": 2025}
]

testimonials_data = [
    {"name": "John Doe", "message": "Ajinkya is a very talented developer!"},
    {"name": "Jane Smith", "message": "His AI projects are impressive!"}
]

class ContactForm(BaseModel):
    name: str
    email: str
    message: str

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Create tables on startup
Base.metadata.create_all(bind=engine)

@app.get("/api/about")
async def get_about():
    return about_data

@app.get("/api/skills")
async def get_skills():
    return skills_data

@app.get("/api/projects")
async def get_projects():
    return projects_data

@app.get("/api/achievements")
async def get_achievements():
    return achievements_data

@app.get("/api/testimonials")
async def get_testimonials():
    return testimonials_data

@app.post("/api/contact")
async def submit_contact_form(contact: ContactForm, db: Session = Depends(get_db)):
    # Persist to SQLite
    record = ContactSubmission(name=contact.name, email=contact.email, message=contact.message)
    db.add(record)
    db.commit()
    db.refresh(record)

    # Append to JSONL file
    out_path = Path(__file__).parent / "contact_submissions.jsonl"
    with out_path.open("a", encoding="utf-8") as f:
        f.write(json.dumps({
            "id": record.id,
            "name": record.name,
            "email": record.email,
            "message": record.message,
            "created_at": record.created_at.isoformat(),
        }, ensure_ascii=False) + "\n")

    return {"message": "Thank you for reaching out! We received your message."}

if __name__ == "__main__":
    public_url = ngrok.connect(8000)
    print(f"FastAPI app is live at {public_url}")
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
