FROM python:3.11-slim

# Instalar dependencias del sistema
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    ffmpeg \
    git \
    && rm -rf /var/lib/apt/lists/*

# Crear directorio de trabajo
WORKDIR /app

# Instalar PyTorch y dependencias
RUN pip install --no-cache-dir \
    torch==2.1.1 \
    torchaudio==2.1.1 \
    --index-url https://download.pytorch.org/whl/cpu

# Instalar Whisper y otras dependencias
RUN pip install --no-cache-dir \
    openai-whisper==20231117 \
    fastapi==0.104.1 \
    uvicorn[standard]==0.24.0 \
    python-multipart==0.0.6 \
    numpy==1.24.3

# Copiar código fuente
COPY . .

# Crear directorio para modelos
RUN mkdir -p /models

# Pre-descargar modelo base de Whisper
RUN python -c "import whisper; whisper.load_model('base')"

# Exponer puerto
EXPOSE 8001

# Variables de entorno
ENV MODEL_DIR=/models
ENV MODEL_SIZE=base

# Comando por defecto
CMD ["uvicorn", "whisper_service:app", "--host", "0.0.0.0", "--port", "8001"]