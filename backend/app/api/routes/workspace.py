from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.db.session import get_db
from app.services.agent_service import AgentService
from app.api.routes.blogs import get_current_brand_id

router = APIRouter(prefix="/workspace", tags=["workspace"])

class GenerateBlogSchema(BaseModel):
    input: str

@router.post("/generate")
async def generate_blog(
    data: GenerateBlogSchema,
    brand_id: str = Depends(get_current_brand_id),
    db: Session = Depends(get_db)
):
    try:
        blog = await AgentService.run_pipeline(data.input, brand_id, db)
        return blog
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
