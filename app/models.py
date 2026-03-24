import datetime
from sqlalchemy import Column, Integer, String, DateTime
from .database import Base

class imageupload(Base):
    __tablename__ = "imageupload"
    
    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, unique=True, index=True)
    image_url = Column(String, unique=True)
    uploaded_at = Column(DateTime, default=datetime.datetime.utcnow)