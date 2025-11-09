# Menggunakan image Python sebagai base image
FROM python:3.9-slim

# Set working directory di dalam container
WORKDIR /app

# Menyalin semua file dari direktori lokal ke dalam container
COPY . /app

# Install dependencies yang tercantum di requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Expose port 8000, karena FastAPI menggunakan port ini
EXPOSE 8085

# Menjalankan aplikasi FastAPI menggunakan Uvicorn sebagai server ASGI
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8085"]
