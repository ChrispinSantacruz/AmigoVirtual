# 🎯 Talking Assistant - Asistente Virtual Interactivo para Niños

Una aplicación móvil en Flutter que funciona como un asistente interactivo estilo Talking Tom, diseñada específicamente para preguntas infantiles. Incluye reconocimiento de voz, procesamiento con IA y síntesis de voz.

## 🚀 Características Principales

- **🎤 Reconocimiento de Voz (STT)**: Convierte la voz del niño a texto usando Whisper
- **🧠 Procesamiento con IA**: Respuestas educativas y apropiadas para niños usando Gemma 3
- **🔊 Síntesis de Voz (TTS)**: Respuestas en voz natural con Coqui TTS y Flutter TTS
- **🎭 Personaje Animado**: Interfaz amigable con animaciones responsive
- **🐳 Arquitectura Dockerizada**: Servicios modulares y escalables

## 📁 Estructura del Proyecto

```
amigo2/
├── talking_assistant/          # App Flutter
│   ├── lib/
│   │   ├── main.dart
│   │   ├── screens/           # Pantallas de la app
│   │   ├── widgets/           # Componentes UI
│   │   ├── services/          # Servicios (Audio, Backend, TTS)
│   │   └── providers/         # State management
│   ├── android/               # Configuración Android
│   └── assets/                # Recursos (imágenes, animaciones)
│
├── backend/                   # API FastAPI principal
│   ├── main.py               # Servidor principal
│   ├── requirements.txt
│   └── Dockerfile
│
├── services/                  # Microservicios Docker
│   ├── whisper/              # Servicio STT
│   ├── gemma/                # Servicio LLM
│   └── tts/                  # Servicio TTS
│
└── docker-compose.yml        # Orquestación completa
```

## 🛠️ Tecnologías Utilizadas

### Frontend (Flutter)
- **Flutter/Dart**: Framework principal
- **flutter_sound**: Grabación de audio
- **flutter_tts**: Text-to-Speech local
- **dio/http**: Comunicación con backend
- **provider**: State management
- **rive/lottie**: Animaciones

### Backend (Python)
- **FastAPI**: API REST principal
- **Whisper**: Speech-to-Text
- **Gemma 3**: Large Language Model
- **Coqui TTS**: Text-to-Speech avanzado
- **Docker**: Contenedorización

## 🚀 Instalación y Ejecución

### Método 1: Solo Backend (Desarrollo Rápido)

```bash
# 1. Clonar el repositorio
cd amigo2/backend

# 2. Crear entorno virtual
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Ejecutar backend
python main.py
```

### Método 2: Docker Completo (Producción)

```bash
# 1. Construir y ejecutar todos los servicios
docker-compose up --build

# Servicios disponibles:
# - Backend principal: http://localhost:8000
# - Whisper STT: http://localhost:8001  
# - Gemma LLM: http://localhost:8002
# - Coqui TTS: http://localhost:8003
```

### Método 3: Flutter + Backend Simple

```bash
# Terminal 1: Backend
cd amigo2/backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py

# Terminal 2: Flutter
cd amigo2/talking_assistant
flutter pub get
flutter run
```

## 📱 Configuración de la App Flutter

### 1. Instalar Dependencias
```bash
cd talking_assistant
flutter pub get
```

### 2. Configurar Backend URL
En `lib/services/backend_service.dart`, ajustar la URL:

```dart
// Para emulador Android
static const String _baseUrl = 'http://10.0.2.2:8000';

// Para dispositivo físico (cambiar por tu IP)
static const String _baseUrl = 'http://192.168.1.100:8000';
```

### 3. Ejecutar App
```bash
flutter run
```

## 🎯 Flujo de Funcionamiento

1. **👦 Niño toca el personaje** → Se inicia la grabación
2. **🎤 Grabación de voz** → Audio se guarda temporalmente  
3. **📡 Envío al backend** → Audio se procesa con Whisper (STT)
4. **🧠 Procesamiento IA** → Texto se envía a Gemma 3 (LLM)
5. **💬 Generación de respuesta** → IA genera respuesta apropiada para niños
6. **🔊 Síntesis de voz** → Respuesta se convierte a audio (TTS)
7. **🎭 Animación del personaje** → Personaje "habla" mientras reproduce audio

## 🔧 APIs Disponibles

### Backend Principal (Puerto 8000)
- `GET /health` - Estado del servicio
- `POST /stt/transcribe` - Audio → Texto
- `POST /llm/chat` - Texto → Respuesta IA
- `POST /process` - Audio → Respuesta completa

### Documentación API
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🎨 Características de la Interfaz

### Personaje Animado
- **Parpadeo automático** cada 2-3 segundos
- **Animación de escucha** cuando está grabando (pulso naranja)
- **Animación de habla** cuando reproduce respuesta (boca se mueve)
- **Mejillas rosadas** cuando está hablando
- **Indicador de micrófono** cuando está escuchando

### Estados Visuales
- 🟢 **Verde**: Listo para hablar
- 🟠 **Naranja**: Escuchando
- 🔵 **Azul**: Procesando
- 🟣 **Morado**: Hablando
- 🔴 **Rojo**: Error

## 🐳 Servicios Docker

### Whisper STT Service (Puerto 8001)
- Transcripción de audio a texto
- Optimizado para español
- Modelo configurable (base, small, medium, large)

### Gemma 3 LLM Service (Puerto 8002) 
- Respuestas apropiadas para niños
- Contexto educativo y positivo
- Longitud limitada para mantener atención

### Coqui TTS Service (Puerto 8003)
- Síntesis de voz en español
- Voz natural y clara
- Optimizado para comprensión infantil

## 📋 Requisitos del Sistema

### Para Flutter
- Flutter SDK 3.9+
- Android Studio / VS Code
- Android SDK (para Android)
- Dispositivo Android / Emulador

### Para Backend
- Python 3.11+
- 4GB RAM mínimo
- Micrófono para testing

### Para Docker Completo
- Docker & Docker Compose
- 8GB RAM recomendado
- GPU opcional (mejora rendimiento de IA)

## 🚀 Próximos Pasos

1. **Mejoras de IA**:
   - Implementar Gemma 3 real (actualmente simulado)
   - Añadir memoria de conversaciones
   - Personalización de respuestas

2. **Funcionalidades Adicionales**:
   - Biblioteca de cuentos
   - Juegos interactivos
   - Sistema de recompensas

3. **Optimizaciones**:
   - Caché de respuestas comunes
   - Compresión de audio
   - Modo offline limitado

## 🛠️ Desarrollo y Testing

### Testing del Backend
```bash
# Verificar salud del servicio
curl http://localhost:8000/health

# Test de chat
curl -X POST http://localhost:8000/llm/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hola, ¿cómo estás?"}'
```

### Testing de la App
```bash
# Ejecutar tests
cd talking_assistant
flutter test

# Análisis de código
flutter analyze
```

## 🤝 Contribuciones

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver `LICENSE` para más detalles.

## 📞 Soporte

Si tienes preguntas o problemas:
1. Revisa la documentación de APIs en `/docs`
2. Verifica los logs de Docker: `docker-compose logs`
3. Verifica permisos de micrófono en Android

---

¡Desarrollado con ❤️ para hacer el aprendizaje de los niños más divertido e interactivo!