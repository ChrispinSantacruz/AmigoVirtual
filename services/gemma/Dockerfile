FROM python:3.11-slim

# Instalar dependencias del sistema
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    git \
    && rm -rf /var/lib/apt/lists/*

# Crear directorio de trabajo
WORKDIR /app

# Instalar PyTorch y dependencias
RUN pip install --no-cache-dir \
    torch==2.1.1 \
    --index-url https://download.pytorch.org/whl/cpu

# Instalar transformers y otras dependencias
RUN pip install --no-cache-dir \
    transformers==4.36.2 \
    accelerate==0.25.0 \
    sentencepiece==0.1.99 \
    fastapi==0.104.1 \
    uvicorn[standard]==0.24.0 \
    numpy==1.24.3

# Copiar código fuente
COPY . .

# Crear directorio para modelos
RUN mkdir -p /models

# Exponer puerto
EXPOSE 8002

# Variables de entorno
ENV MODEL_DIR=/models
ENV MODEL_NAME=google/gemma-2b-it
ENV MAX_LENGTH=512
ENV DEVICE=cpu

# Comando por defecto
CMD ["uvicorn", "gemma_service:app", "--host", "0.0.0.0", "--port", "8002"]