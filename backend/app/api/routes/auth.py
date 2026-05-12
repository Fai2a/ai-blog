from fastapi import APIRouter, Depends, HTTPException, Response, Request
from sqlalchemy.orm import Session
from pydantic import BaseModel, EmailStr
from app.db.session import get_db
from app.db.models import Brand
from app.core.security import hash_password, verify_password, create_access_token, decode_token

router = APIRouter(prefix="/auth", tags=["auth"])

class SignupSchema(BaseModel):
    email: EmailStr
    password: str
    brand_name: str

class LoginSchema(BaseModel):
    email: EmailStr
    password: str

@router.post("/signup")
def signup(data: SignupSchema, db: Session = Depends(get_db)):
    db_brand = db.query(Brand).filter(Brand.email == data.email).first()
    if db_brand:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    brand = Brand(
        email=data.email,
        password_hash=hash_password(data.password),
        brand_name=data.brand_name
    )
    db.add(brand)
    db.commit()
    db.refresh(brand)
    return {"message": "Brand created successfully"}

@router.post("/login")
def login(data: LoginSchema, response: Response, db: Session = Depends(get_db)):
    brand = db.query(Brand).filter(Brand.email == data.email).first()
    if not brand or not verify_password(data.password, brand.password_hash):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    token = create_access_token({"sub": str(brand.id)})
    response.set_cookie(
        key="access_token",
        value=token,
        httponly=True,
        max_age=604800, # 7 days
        samesite="lax"
    )
    return {"message": "Login successful"}

@router.post("/logout")
def logout(response: Response):
    response.delete_cookie("access_token")
    return {"message": "Logged out"}

@router.get("/me")
def get_me(request: Request, db: Session = Depends(get_db)):
    token = request.cookies.get("access_token")
    if not token:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    payload = decode_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="Invalid token")
    
    brand_id = payload.get("sub")
    brand = db.query(Brand).filter(Brand.id == brand_id).first()
    if not brand:
        raise HTTPException(status_code=401, detail="Brand not found")
    
    return {
        "id": brand.id,
        "email": brand.email,
        "brand_name": brand.brand_name
    }
