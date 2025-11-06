from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

from .database import Base


class ContactSubmission(Base):
    __tablename__ = "contact_submissions"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    email = Column(String(320), nullable=False)
    message = Column(String(5000), nullable=False)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)


