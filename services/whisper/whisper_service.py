from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import whisper
import tempfile
import os
import logging
from pydantic import BaseModel

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Crear aplicación FastAPI
app = FastAPI(title="Whisper STT Service")

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Modelos de respuesta
class TranscriptionResponse(BaseModel):
    text: str
    language: str
    confidence: float

# Cargar modelo Whisper al inicio
model_size = os.getenv("MODEL_SIZE", "base")
logger.info(f"Cargando modelo Whisper: {model_size}")
whisper_model = whisper.load_model(model_size)
logger.info("Modelo Whisper cargado exitosamente")

@app.get("/health")
async def health_check():
    return {"status": "healthy", "model": model_size}

@app.post("/transcribe", response_model=TranscriptionResponse)
async def transcribe_audio(audio: UploadFile = File(...)):
    """Transcribe audio usando Whisper"""
    
    if not audio.content_type or not audio.content_type.startswith('audio'):
        raise HTTPException(status_code=400, detail="El archivo debe ser de audio")
    
    try:
        # Guardar archivo temporal
        with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as temp_file:
            content = await audio.read()
            temp_file.write(content)
            temp_path = temp_file.name
        
        # Transcribir con Whisper
        logger.info(f"Transcribiendo archivo: {temp_path}")
        result = whisper_model.transcribe(
            temp_path,
            language="es",  # Forzar español para mejor precisión
            fp16=False,     # Usar fp32 para mejor compatibilidad
        )
        
        # Limpiar archivo temporal
        os.unlink(temp_path)
        
        # Extraer información
        text = result["text"].strip()
        language = result.get("language", "es")
        
        # Calcular confianza promedio de los segmentos
        segments = result.get("segments", [])
        confidence = 0.0
        if segments:
            confidence = sum(seg.get("confidence", 0.0) for seg in segments) / len(segments)
        
        logger.info(f"Transcripción exitosa: {text[:100]}...")
        
        return TranscriptionResponse(
            text=text,
            language=language,
            confidence=confidence
        )
        
    except Exception as e:
        logger.error(f"Error en transcripción: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error transcribiendo audio: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)