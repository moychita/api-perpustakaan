from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from database import get_db
from models.user import User
from auth.security import verify_password, create_access_token

router = APIRouter(tags=["Authentication"])

# LOGIN: Verifikasi password dan berikan Token JWT
@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    # Cari user di database
    user = db.query(User).filter(User.username == form_data.username).first()
    
    # Jika user tidak ada atau password salah
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Username atau password salah")
    
    # Jika sukses, buatkan token
    access_token = create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}