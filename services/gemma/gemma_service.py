from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch
import logging
import os
from pydantic import BaseModel
from typing import Optional

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Crear aplicación FastAPI
app = FastAPI(title="Gemma 3 LLM Service")

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Modelos de datos
class ChatRequest(BaseModel):
    message: str
    context: Optional[str] = None
    max_length: Optional[int] = 512
    temperature: Optional[float] = 0.7

class ChatResponse(BaseModel):
    response: str
    tokens_used: int

# Variables globales para modelo y tokenizer
tokenizer = None
model = None

# Configuración
MODEL_NAME = os.getenv("MODEL_NAME", "google/gemma-2b-it")
MAX_LENGTH = int(os.getenv("MAX_LENGTH", "512"))
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

async def load_model():
    """Cargar modelo y tokenizer"""
    global tokenizer, model
    
    try:
        logger.info(f"Cargando modelo {MODEL_NAME} en {DEVICE}...")
        
        # Cargar tokenizer
        tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
        if tokenizer.pad_token is None:
            tokenizer.pad_token = tokenizer.eos_token
        
        # Cargar modelo
        model = AutoModelForCausalLM.from_pretrained(
            MODEL_NAME,
            torch_dtype=torch.float16 if DEVICE == "cuda" else torch.float32,
            device_map="auto" if DEVICE == "cuda" else None,
            low_cpu_mem_usage=True,
        )
        
        if DEVICE == "cpu":
            model = model.to(DEVICE)
        
        logger.info("Modelo cargado exitosamente")
        
    except Exception as e:
        logger.error(f"Error cargando modelo: {str(e)}")
        raise e

@app.on_event("startup")
async def startup_event():
    """Cargar modelo al iniciar la aplicación"""
    await load_model()

@app.get("/health")
async def health_check():
    model_loaded = model is not None and tokenizer is not None
    return {
        "status": "healthy" if model_loaded else "loading",
        "model": MODEL_NAME,
        "device": DEVICE,
        "model_loaded": model_loaded
    }

@app.post("/chat", response_model=ChatResponse)
async def chat_with_gemma(request: ChatRequest):
    """Generar respuesta usando Gemma 3"""
    
    if model is None or tokenizer is None:
        raise HTTPException(status_code=503, detail="Modelo no está listo")
    
    try:
        # Construir prompt para niños
        context = request.context or "Eres un asistente amigable para niños."
        
        # Template mejorado para respuestas apropiadas para niños
        prompt_template = f"""<start_of_turn>system
{context}

Instrucciones importantes:
- Responde de forma simple y apropiada para niños de 5-12 años
- Usa lenguaje positivo y educativo
- Explica conceptos complicados de manera fácil de entender
- Sé paciente y alentador
- Mantén las respuestas relativamente cortas (1-3 oraciones)
- Usa ejemplos familiares para los niños
<end_of_turn>

<start_of_turn>user
{request.message}
<end_of_turn>

<start_of_turn>model
"""

        # Tokenizar input
        inputs = tokenizer(
            prompt_template,
            return_tensors="pt",
            truncation=True,
            max_length=2048,
            padding=True
        ).to(DEVICE)
        
        # Generar respuesta
        with torch.no_grad():
            outputs = model.generate(
                **inputs,
                max_new_tokens=min(request.max_length or MAX_LENGTH, 256),
                temperature=request.temperature or 0.7,
                do_sample=True,
                top_p=0.9,
                top_k=50,
                repetition_penalty=1.1,
                pad_token_id=tokenizer.eos_token_id,
                eos_token_id=tokenizer.eos_token_id,
            )
        
        # Decodificar respuesta
        full_response = tokenizer.decode(outputs[0], skip_special_tokens=True)
        
        # Extraer solo la respuesta del modelo
        response_start = full_response.find("<start_of_turn>model\n")
        if response_start != -1:
            response = full_response[response_start + len("<start_of_turn>model\n"):].strip()
        else:
            response = full_response[len(prompt_template):].strip()
        
        # Limpiar respuesta
        response = response.replace("<end_of_turn>", "").strip()
        
        # Limitar longitud para niños
        if len(response) > 300:
            sentences = response.split('. ')
            response = '. '.join(sentences[:2])
            if not response.endswith('.'):
                response += '.'
        
        tokens_used = len(outputs[0])
        
        logger.info(f"Respuesta generada: {response[:100]}...")
        
        return ChatResponse(
            response=response,
            tokens_used=tokens_used
        )
        
    except Exception as e:
        logger.error(f"Error generando respuesta: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error generando respuesta: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8002)