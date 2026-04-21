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
| POST | `/users/register` | Registrasi user baru | ✅ |
| POST | `/auth/login` | Login dan mendapatkan token | ✅ |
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

