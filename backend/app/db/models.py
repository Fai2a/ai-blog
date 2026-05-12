import uuid
from datetime import datetime
from sqlalchemy import Column, String, Text, DateTime, ForeignKey, JSON
from app.db.session import Base

class Brand(Base):
    __tablename__ = "brands"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    email = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)
    brand_name = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class Blog(Base):
    __tablename__ = "blogs"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    brand_id = Column(String, ForeignKey("brands.id"))

    title = Column(String)
    content = Column(Text)
    meta_description = Column(String)
    image_url = Column(String)

    keyword_targets = Column(JSON)
    source_url = Column(String, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)
