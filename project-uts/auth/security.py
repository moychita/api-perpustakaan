import hashlib
from datetime import datetime, timedelta
from jose import jwt

# Kunci rahasia untuk membuat token
SECRET_KEY = "rahasia_negara_calon_eskom"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30 # Token hangus dalam 30 menit

# Menggunakan hashlib bawaan Python (TIDAK PERLU INSTALL PASSLIB)
def get_password_hash(password: str):
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(plain_password: str, hashed_password: str):
    # Cek apakah hash password yang diketik sama dengan yang di database
    return get_password_hash(plain_password) == hashed_password

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt