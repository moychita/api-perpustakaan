from fastapi import FastAPI
from database import engine, Base
from models import user, peminjaman
from routers import user as user_router
from routers import peminjaman as peminjaman_router # <-- 1. Tambahkan import ini
from routers import auth as auth_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API Sistem Perpustakaan",
    description="Proyek UTS Pemrograman Web Lanjutan - Diani Annisah (H071241043)",
    version="1.0.0"
)

app.include_router(user_router.router)
app.include_router(peminjaman_router.router) # <-- 2. Daftarkan routernya di sini
app.include_router(auth_router.router)

# Tambahkan tags=["Root"] di dalam kurung
@app.get("/", tags=["Root"])
def read_root():
    return {
        "message": "Selamat datang di API Perpustakaan!",
        "hint": "Buka URL /docs di browser untuk melihat dokumentasi Swagger UI"
    }