from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String) # Disiapkan untuk JWT nanti

    # Relasi One-to-Many ke tabel peminjaman
    peminjaman = relationship("Peminjaman", back_populates="pemilik")