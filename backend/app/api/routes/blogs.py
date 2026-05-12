from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.db.models import Blog, Brand
from app.core.security import decode_token
import uuid

router = APIRouter(prefix="/blogs", tags=["blogs"])

def get_current_brand_id(request: Request):
    token = request.cookies.get("access_token")
    if not token:
        raise HTTPException(status_code=401, detail="Not authenticated")
    payload = decode_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="Invalid token")
    return payload.get("sub")

@router.get("/")
def get_blogs(brand_id: str = Depends(get_current_brand_id), db: Session = Depends(get_db)):
    blogs = db.query(Blog).filter(Blog.brand_id == brand_id).order_by(Blog.created_at.desc()).all()
    return blogs

@router.get("/{blog_id}")
def get_blog(blog_id: str, brand_id: str = Depends(get_current_brand_id), db: Session = Depends(get_db)):
    blog = db.query(Blog).filter(Blog.id == blog_id, Blog.brand_id == brand_id).first()
    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")
    return blog

@router.post("/{blog_id}/audit")
async def audit_blog(
    blog_id: str,
    brand_id: str = Depends(get_current_brand_id),
    db: Session = Depends(get_db)
):
    from app.agents.geo_agent import GEOAgent
    blog = db.query(Blog).filter(Blog.id == blog_id, Blog.brand_id == brand_id).first()
    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")
    
    try:
        report = await GEOAgent.audit(blog.content)
        return report
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/{blog_id}")
def delete_blog(blog_id: str, brand_id: str = Depends(get_current_brand_id), db: Session = Depends(get_db)):
    blog = db.query(Blog).filter(Blog.id == blog_id, Blog.brand_id == brand_id).first()
    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")
    
    db.delete(blog)
    db.commit()
    return {"message": "Blog deleted successfully"}
