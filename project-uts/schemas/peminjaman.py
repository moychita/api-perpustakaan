from pydantic import BaseModel

class PeminjamanBase(BaseModel):
    judul_buku: str
    tanggal_pinjam: str

class PeminjamanCreate(PeminjamanBase):
    user_id: int  # <-- Ini penting agar kita bisa menyambungkan peminjaman ke user tertentu

class PeminjamanResponse(PeminjamanBase):
    id: int
    user_id: int

    class Config:
        from_attributes = True