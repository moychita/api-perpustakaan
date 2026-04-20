from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Peminjaman(Base):
    __tablename__ = "peminjaman"

    id = Column(Integer, primary_key=True, index=True)
    judul_buku = Column(String, index=True)
    tanggal_pinjam = Column(String)
    
    # Foreign key yang mengarah ke id di tabel users
    user_id = Column(Integer, ForeignKey("users.id"))

    # Menyambungkan kembali ke model User
    pemilik = relationship("User", back_populates="peminjaman")