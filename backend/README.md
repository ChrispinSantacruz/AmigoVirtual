# Talking Assistant Backend

API REST desarrollada con FastAPI para el asistente virtual interactivo.

## Características

- **STT (Speech-to-Text)**: Endpoint para transcribir audio
- **LLM**: Endpoint para generar respuestas con IA
- **Procesamiento completo**: Endpoint que combina STT + LLM
- **Health Check**: Verificación del estado de los servicios

## Instalación y ejecución

### Desarrollo (con simulaciones)

```bash
# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar servidor
python main.py
```

El servidor estará disponible en `http://localhost:8000`

### Documentación API

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Endpoints

### Health Check
- **GET** `/health` - Verifica el estado del servicio

### Speech-to-Text
- **POST** `/stt/transcribe` - Convierte audio a texto
  - Body: `multipart/form-data` con archivo de audio

### LLM Chat
- **POST** `/llm/chat` - Genera respuesta del asistente
  - Body: `{"message": "texto del usuario", "context": "contexto opcional"}`

### Procesamiento Completo
- **POST** `/process` - Audio → STT → LLM → Respuesta
  - Body: `multipart/form-data` con archivo de audio

## Implementación con servicios reales

### Para usar Whisper real:

1. Descomenta las dependencias de Whisper en `requirements.txt`
2. Instala dependencias adicionales:
   ```bash
   pip install openai-whisper torch torchaudio
   ```
3. Reemplaza `MockSTTService` con implementación real:
   ```python
   import whisper
   
   class WhisperSTTService:
       def __init__(self):
           self.model = whisper.load_model("base")
       
       def transcribe_audio(self, audio_path: str) -> str:
           result = self.model.transcribe(audio_path)
           return result["text"]
   ```

### Para usar Gemma 3 real:

1. Descomenta las dependencias de transformers en `requirements.txt`
2. Instala dependencias adicionales:
   ```bash
   pip install transformers torch
   ```
3. Reemplaza `MockLLMService` con implementación real usando Gemma 3

### Docker

Crear `Dockerfile`:
```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Construir y ejecutar:
```bash
docker build -t talking-assistant-backend .
docker run -p 8000:8000 talking-assistant-backend
```

## Configuración para Flutter

En la app de Flutter, configurar la URL base:
```dart
// Para emulador Android
static const String _baseUrl = 'http://10.0.2.2:8000';

// Para dispositivo físico (cambiar IP)
static const String _baseUrl = 'http://192.168.1.100:8000';
```

## Notas

- El backend actual usa simulaciones para desarrollo rápido
- Para producción, implementar servicios reales de STT y LLM
- Considerar rate limiting y autenticación para producción
- Configurar CORS apropiadamente para producción