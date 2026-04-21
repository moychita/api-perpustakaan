# 📚 Sistem Informasi Perpustakaan (Backend API)
Project ini merupakan **RESTful API** yang dibuat untuk mengelola data buku, data pengguna (users), serta transaksi peminjaman di perpustakaan. API ini berfungsi sebagai penghubung antara aplikasi frontend (mobile/web) dengan server dan database sehingga proses pengelolaan data dapat dilakukan secara efisien.
---
## 🚀 Fitur Utama
### 👤 User Management
- Registrasi pengguna baru
- Login user
- Autentikasi menggunakan token
### 📖 Book Management
- Menambahkan data buku
- Melihat daftar buku
- Mengubah data buku
- Menghapus data buku
### 📦 Transaksi Peminjaman
- Mencatat peminjaman buku
- Menghubungkan transaksi dengan data user
- Menyimpan riwayat peminjaman
### 🔐 Security
- Menggunakan **Bearer Token Authentication**
- Endpoint tertentu hanya dapat diakses user yang sudah login
---
## 🛠️ Tech Stack & Library
Project ini dibangun menggunakan teknologi berikut:
- **FastAPI** → Framework backend modern dan cepat
- **Python** → Bahasa pemrograman utama
- **MySQL** → Database penyimpanan data
- **SQLAlchemy** → ORM untuk mengelola database
- **Pydantic** → Validasi data request/response
- **Uvicorn** → ASGI server untuk menjalankan FastAPI
- **JSON** → Format pertukaran data client-server
- **Postman** → Testing endpoint API
---
## 📡 Endpoint API
| Method | Endpoint | Fungsi | Auth |
|--------|----------|--------|------|
| POST | `/users/register` | Registrasi user baru | ❌ |
| POST | `/auth/login` | Login dan mendapatkan token | ❌ |
| GET | `/users` | Melihat semua user | ✅ |
| GET | `/books` | Melihat semua buku | ✅ |
| POST | `/books` | Menambah buku baru | ✅ |
| PUT | `/books/{id}` | Update data buku | ✅ |
| DELETE | `/books/{id}` | Hapus buku | ✅ |
| POST | `/peminjaman` | Membuat transaksi peminjaman | ✅ |
| GET | `/peminjaman` | Melihat data peminjaman | ✅ |
---
## ⚠️ HTTP Status Code
| Code | Keterangan |
|------|------------|
| 200 OK | Request berhasil |
| 201 Created | Data berhasil dibuat |
| 204 No Content | Data berhasil dihapus |
| 400 Bad Request | Request tidak valid |
| 401 Unauthorized | Token salah / tidak ada |
| 404 Not Found | Endpoint atau data tidak ditemukan |
| 422 Unprocessable Entity | Validasi data gagal |
| 500 Internal Server Error | Error pada server |
---
## 📝 Contoh Request JSON
### 📌 Register User
```json
{
  "username": "diani",
  "password": "123456"
}

📌 Login

{
  "username": "diani",
  "password": "123456"
}

📌 Tambah Buku

{
  "judul": "Hujan",
  "penulis": "Tere Liye",
  "tahun": 2016
}

📌 Peminjaman Buku

{
  "judul_buku": "Hujan",
  "tanggal_pinjam": "21 Apr 2026",
  "user_id": 1
}

⸻

▶️ Cara Menjalankan Project

1️⃣ Clone Repository

git clone https://github.com/username/api-perpustakaan.git
cd api-perpustakaan

2️⃣ Install Dependency

pip install -r requirements.txt

3️⃣ Jalankan Server

uvicorn main:app --reload

4️⃣ Buka Dokumentasi API

http://127.0.0.1:8000/docs

⸻

🧪 Testing Menggunakan Postman

1. Buka Postman
2. Import collection atau masukkan endpoint manual
3. Login untuk mendapatkan token
4. Tambahkan token ke tab Authorization
5. Test endpoint CRUD dan transaksi peminjaman

⸻

👨‍💻 Kontributor

Project ini dikembangkan oleh Diani Annisah sebagai bagian dari tugas praktikum Sistem Informasi Universitas Hasanuddin.

⸻

⭐ Catatan

Project ini dapat dikembangkan lebih lanjut dengan fitur:

* Upload cover buku
* Role Admin & User
* Riwayat pengembalian
* Denda keterlambatan
* Dashboard statistik
* Integrasi frontend Android / Web

