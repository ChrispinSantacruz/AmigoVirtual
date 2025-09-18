from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from TTS.api import TTS
import tempfile
import os
import logging
from pydantic import BaseModel
from typing import Optional

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Crear aplicación FastAPI
app = FastAPI(title="Coqui TTS Service")

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Modelos de datos
class TTSRequest(BaseModel):
    text: str
    language: Optional[str] = "es"
    speaker: Optional[str] = None
    speed: Optional[float] = 1.0

class TTSResponse(BaseModel):
    audio_url: str
    duration: float
    sample_rate: int

# Variables globales
tts_model = None

# Configuración
MODEL_NAME = os.getenv("MODEL_NAME", "tts_models/es/css10/vits")
LANGUAGE = os.getenv("LANGUAGE", "es")

async def load_tts_model():
    """Cargar modelo TTS"""
    global tts_model
    
    try:
        logger.info(f"Cargando modelo TTS: {MODEL_NAME}")
        
        # Cargar modelo Coqui TTS
        tts_model = TTS(
            model_name=MODEL_NAME,
            progress_bar=False,
            gpu=False  # Usar CPU por compatibilidad
        )
        
        logger.info("Modelo TTS cargado exitosamente")
        
    except Exception as e:
        logger.error(f"Error cargando modelo TTS: {str(e)}")
        # Fallback a modelo básico
        try:
            logger.info("Intentando cargar modelo TTS básico...")
            tts_model = TTS(model_name="tts_models/en/ljspeech/tacotron2-DDC")
            logger.info("Modelo TTS básico cargado")
        except Exception as e2:
            logger.error(f"Error cargando modelo básico: {str(e2)}")
            raise e2

@app.on_event("startup")
async def startup_event():
    """Cargar modelo al iniciar la aplicación"""
    await load_tts_model()

@app.get("/health")
async def health_check():
    model_loaded = tts_model is not None
    return {
        "status": "healthy" if model_loaded else "loading",
        "model": MODEL_NAME,
        "language": LANGUAGE,
        "model_loaded": model_loaded
    }

@app.post("/synthesize")
async def synthesize_speech(request: TTSRequest):
    """Sintetizar voz desde texto"""
    
    if tts_model is None:
        raise HTTPException(status_code=503, detail="Modelo TTS no está listo")
    
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="El texto no puede estar vacío")
    
    try:
        # Crear archivo temporal para el audio
        with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as temp_file:
            output_path = temp_file.name
        
        # Limpiar texto para TTS
        clean_text = _clean_text_for_tts(request.text)
        
        logger.info(f"Sintetizando: {clean_text[:100]}...")
        
        # Generar audio
        tts_model.tts_to_file(
            text=clean_text,
            file_path=output_path,
            speaker=request.speaker,
            language=request.language or LANGUAGE,
        )
        
        # Verificar que el archivo se creó
        if not os.path.exists(output_path):
            raise HTTPException(status_code=500, detail="Error generando archivo de audio")
        
        logger.info(f"Audio generado: {output_path}")
        
        # Retornar archivo de audio
        return FileResponse(
            output_path,
            media_type="audio/wav",
            filename="speech.wav",
            headers={"Cache-Control": "no-cache"}
        )
        
    except Exception as e:
        logger.error(f"Error sintetizando voz: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error sintetizando voz: {str(e)}")

@app.post("/synthesize_base64")
async def synthesize_speech_base64(request: TTSRequest):
    """Sintetizar voz y retornar como base64"""
    
    if tts_model is None:
        raise HTTPException(status_code=503, detail="Modelo TTS no está listo")
    
    try:
        import base64
        
        # Crear archivo temporal
        with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as temp_file:
            output_path = temp_file.name
        
        # Limpiar texto
        clean_text = _clean_text_for_tts(request.text)
        
        # Generar audio
        tts_model.tts_to_file(
            text=clean_text,
            file_path=output_path,
            speaker=request.speaker,
            language=request.language or LANGUAGE,
        )
        
        # Leer archivo y convertir a base64
        with open(output_path, 'rb') as audio_file:
            audio_data = audio_file.read()
            audio_base64 = base64.b64encode(audio_data).decode('utf-8')
        
        # Limpiar archivo temporal
        os.unlink(output_path)
        
        return {
            "audio_base64": audio_base64,
            "content_type": "audio/wav"
        }
        
    except Exception as e:
        logger.error(f"Error sintetizando voz (base64): {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error sintetizando voz: {str(e)}")

def _clean_text_for_tts(text: str) -> str:
    """Limpiar texto para mejorar la síntesis"""
    # Reemplazar abreviaciones
    text = text.replace('Dr.', 'Doctor')
    text = text.replace('Sra.', 'Señora')
    text = text.replace('Sr.', 'Señor')
    text = text.replace('etc.', 'etcétera')
    
    # Mejorar pronunciación de números
    text = text.replace('1', 'uno')
    text = text.replace('2', 'dos')
    text = text.replace('3', 'tres')
    text = text.replace('4', 'cuatro')
    text = text.replace('5', 'cinco')
    
    # Limpiar caracteres problemáticos
    text = text.replace('\n', ' ')
    text = text.replace('\t', ' ')
    
    # Normalizar espacios
    import re
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text

@app.get("/models")
async def list_models():
    """Listar modelos TTS disponibles"""
    try:
        available_models = TTS.list_models()
        spanish_models = [model for model in available_models if '/es/' in model or 'spanish' in model.lower()]
        
        return {
            "current_model": MODEL_NAME,
            "spanish_models": spanish_models,
            "all_models": available_models[:10]  # Limitar para no sobrecargar
        }
    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8003)