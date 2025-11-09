
# FastAPI ML API dengan Docker

API ini menggunakan **FastAPI** untuk menerima input data, melakukan prediksi menggunakan model Machine Learning, dan menyimpan hasil prediksi ke dalam database SQLite. Aplikasi ini dijalankan di dalam **Docker** untuk mempermudah pengelolaan dependensi dan distribusi.

## Fitur
- **API Prediksi**: Endpoint untuk menerima data input dan menghasilkan prediksi menggunakan model machine learning.
- **Database**: Menyimpan input data dan hasil prediksi di database SQLite untuk pelacakan.
- **Docker**: Mengemas aplikasi dalam container untuk mempermudah deployment di berbagai lingkungan.

## Struktur Proyek
```
/project-directory
    ├── app.py            # Aplikasi FastAPI
    ├── Dockerfile        # File Docker untuk membangun image
    ├── requirements.txt  # Daftar dependensi
```

## Persyaratan
Sebelum menjalankan aplikasi, pastikan Anda memiliki hal-hal berikut:
- **Docker**: Docker harus terinstal di komputer Anda.
- **Python**: Jika Anda ingin menjalankan aplikasi tanpa Docker, pastikan Python 3.8+ terinstal.

## Langkah-langkah Menjalankan Aplikasi dengan Docker

### 1. Clone Repository

Jika Anda belum memiliki salinan proyek ini, Anda dapat mengkloningnya ke mesin lokal Anda:

```bash
git clone https://github.com/username/repo-name.git
cd repo-name
```

### 2. Bangun Docker Image

Setelah Anda berada di dalam direktori proyek, bangun Docker image dengan menjalankan perintah berikut:

```bash
docker build -t ml-api-fastapi .
```

Ini akan membaca file **Dockerfile**, menginstal semua dependensi yang tercantum di **requirements.txt**, dan membangun Docker image yang bernama `ml-api-fastapi`.

### 3. Jalankan Docker Container

Setelah Docker image berhasil dibangun, jalankan container dengan perintah:

```bash
docker run -p 8000:8000 ml-api-fastapi
```

Perintah ini akan menjalankan aplikasi di dalam container dan memetakan port **8000** dari container ke port **8000** di komputer lokal Anda.

### 4. Akses API

Setelah aplikasi berjalan, Anda dapat mengakses API melalui URL berikut di browser:

```
http://localhost:8000
```

Anda akan melihat **Swagger UI** yang disediakan oleh FastAPI, yang memungkinkan Anda untuk menguji endpoint API.

### 5. Menggunakan API untuk Prediksi

Untuk melakukan prediksi menggunakan API, kirimkan **POST request** ke endpoint `/predict` dengan menggunakan alat seperti **Postman** atau **curl**. Berikut adalah contoh menggunakan **curl**:

```bash
curl -X 'POST'   'http://localhost:8000/predict'   -H 'Content-Type: application/json'   -d '{
  "input": [5.1, 3.5, 1.4, 0.2]
}'
```

Response JSON yang akan diterima:

```json
{
  "prediction": 0
}
```

### 6. Memeriksa Database

Setiap prediksi yang dibuat akan disimpan di database SQLite lokal `predictions.db`. Anda dapat memeriksa isi database ini menggunakan alat database SQLite.

Untuk memverifikasi bahwa data disimpan, Anda bisa menggunakan SQLite browser atau perintah SQL seperti ini:

```bash
sqlite3 predictions.db "SELECT * FROM predictions;"
```

Ini akan menampilkan semua input dan hasil prediksi yang telah disimpan.

## Troubleshooting

### 1. Docker Tidak Berjalan

Jika Anda menerima pesan kesalahan seperti `error during connect`, pastikan bahwa **Docker Desktop** berjalan di sistem Anda. Coba restart Docker Desktop dan pastikan Anda dapat menjalankan perintah Docker di terminal.

### 2. Kesalahan saat Menginstal Dependensi

Jika terjadi kesalahan saat instalasi dependensi menggunakan `pip install`, periksa koneksi internet Anda dan pastikan file **`requirements.txt`** tidak mengandung kesalahan. Jika masalah berlanjut, coba tambahkan opsi `--trusted-host` saat instalasi:

```Dockerfile
RUN pip install --no-cache-dir --trusted-host pypi.org --trusted-host pypi.python.org --trusted-host=files.pythonhosted.org -r requirements.txt
```

### 3. Masalah dengan Versi Python

Jika ada masalah dengan versi Python, coba ubah base image di **Dockerfile** untuk menggunakan versi Python yang lebih rendah (misalnya, `python:3.8-slim`).

```Dockerfile
FROM python:3.8-slim
```

## Menjalankan Aplikasi Tanpa Docker

Jika Anda lebih memilih untuk menjalankan aplikasi ini tanpa Docker, Anda bisa mengikuti langkah-langkah berikut:

1. **Instal Dependensi**:

   Pastikan Python 3.8+ terinstal, kemudian instal dependensi dengan menjalankan:

   ```bash
   pip install -r requirements.txt
   ```

2. **Jalankan Aplikasi**:

   Setelah dependensi terinstal, jalankan aplikasi FastAPI dengan menggunakan **Uvicorn**:

   ```bash
   uvicorn app:app --reload
   ```

Aplikasi akan berjalan di `http://localhost:8000`.

## Lisensi

Proyek ini dilisensikan di bawah **MIT License**.

## Kontak

Jika Anda memiliki pertanyaan atau saran, silakan hubungi saya di [email@example.com].
