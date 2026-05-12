from sqlalchemy.orm import sessionmaker
import sys
import os

sys.path.append(os.getcwd())
from app.db.session import SessionLocal
from app.db.models import Blog

db = SessionLocal()

blogs = db.query(Blog).order_by(Blog.created_at.desc()).limit(5).all()
for b in blogs:
    print(f"ID: {b.id}, Title: {b.title}, Image URL: {b.image_url}, Source: {b.source_url}")
