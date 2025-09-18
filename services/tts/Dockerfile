FROM python:3.11-slim

# Instalar dependencias del sistema
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    ffmpeg \
    espeak \
    espeak-data \
    libespeak1 \
    libespeak-dev \
    libsndfile1 \
    && rm -rf /var/lib/apt/lists/*

# Crear directorio de trabajo
WORKDIR /app

# Instalar PyTorch y dependencias
RUN pip install --no-cache-dir \
    torch==2.1.1 \
    torchaudio==2.1.1 \
    --index-url https://download.pytorch.org/whl/cpu

# Instalar Coqui TTS y otras dependencias
RUN pip install --no-cache-dir \
    TTS==0.20.6 \
    fastapi==0.104.1 \
    uvicorn[standard]==0.24.0 \
    soundfile==0.12.1 \
    librosa==0.10.1 \
    numpy==1.24.3 \
    scipy==1.11.4

# Copiar código fuente
COPY . .

# Crear directorio para modelos
RUN mkdir -p /models

# Exponer puerto
EXPOSE 8003

# Variables de entorno
ENV MODEL_DIR=/models
ENV MODEL_NAME=tts_models/es/css10/vits
ENV LANGUAGE=es

# Comando por defecto
CMD ["uvicorn", "tts_service:app", "--host", "0.0.0.0", "--port", "8003"]