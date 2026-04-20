from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordBearer # <-- Import baru
from jose import jwt, JWTError # <-- Import baru

from models.peminjaman import Peminjaman
from models.user import User
from schemas.peminjaman import PeminjamanCreate, PeminjamanResponse
from database import get_db
from auth.security import SECRET_KEY, ALGORITHM # <-- Import kunci rahasia

router = APIRouter(prefix="/peminjaman", tags=["Peminjaman"])

# Setup "Gembok" yang menunjuk ke URL /login
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

# Fungsi untuk memverifikasi siapa pemegang gembok (token) ini
def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    credentials_exception = HTTPException(status_code=401, detail="Token tidak valid atau sudah kadaluarsa")
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    
    user = db.query(User).filter(User.username == username).first()
    if user is None:
        raise credentials_exception
    return user

# CREATE: Sekarang terproteksi! Wajib ada current_user
@router.post("/", response_model=PeminjamanResponse, status_code=201)
def create_peminjaman(
    peminjaman: PeminjamanCreate, 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user) # <-- Syarat masuk: Harus punya token yang valid!
):
    # Kita tidak perlu lagi mengecek manual apakah user ada, 
    # karena token sudah membuktikan user itu valid.
    # Bahkan, kita bisa otomatiskan user_id-nya dari token!
    
    new_peminjaman = Peminjaman(
        judul_buku=peminjaman.judul_buku,
        tanggal_pinjam=peminjaman.tanggal_pinjam,
        user_id=current_user.id # Ambil ID dari user yang sedang login
    )
    
    db.add(new_peminjaman)
    db.commit()
    db.refresh(new_peminjaman)
    return new_peminjaman

# READ dan DELETE biarkan seperti sebelumnya (atau mau diproteksi juga boleh)
@router.get("/", response_model=list[PeminjamanResponse])
def get_semua_peminjaman(db: Session = Depends(get_db)):
    return db.query(Peminjaman).all()

@router.delete("/{peminjaman_id}", status_code=204)
def delete_peminjaman(peminjaman_id: int, db: Session = Depends(get_db)):
    db_peminjaman = db.query(Peminjaman).filter(Peminjaman.id == peminjaman_id).first()
    if not db_peminjaman:
        raise HTTPException(status_code=404, detail="Data peminjaman tidak ditemukan")
    db.delete(db_peminjaman)
    db.commit()
    return {"message": "Data peminjaman berhasil dihapus"}

# READ BY ID: Mengambil satu data peminjaman
@router.get("/{peminjaman_id}", response_model=PeminjamanResponse)
def get_peminjaman_by_id(peminjaman_id: int, db: Session = Depends(get_db)):
    db_peminjaman = db.query(Peminjaman).filter(Peminjaman.id == peminjaman_id).first()
    if not db_peminjaman:
        raise HTTPException(status_code=404, detail="Data peminjaman tidak ditemukan")
    return db_peminjaman

# UPDATE: Mengubah data peminjaman (Terproteksi JWT)
@router.put("/{peminjaman_id}", response_model=PeminjamanResponse)
def update_peminjaman(
    peminjaman_id: int, 
    peminjaman_update: PeminjamanCreate, 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user) # Wajib login
):
    db_peminjaman = db.query(Peminjaman).filter(Peminjaman.id == peminjaman_id).first()
    if not db_peminjaman:
        raise HTTPException(status_code=404, detail="Data peminjaman tidak ditemukan")
    
    # Keamanan tambahan: Cek apakah yang mau mengubah data adalah yang meminjam
    if db_peminjaman.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Tidak diizinkan mengubah data orang lain")
    
    # Update data
    db_peminjaman.judul_buku = peminjaman_update.judul_buku
    db_peminjaman.tanggal_pinjam = peminjaman_update.tanggal_pinjam
    
    db.commit()
    db.refresh(db_peminjaman)
    return db_peminjaman