# 🚀 Inicio Rápido - Talking Assistant

## ⚡ Desarrollo Rápido (Solo Backend Simulado)

### 1. Backend (Terminal 1)
```bash
cd amigo2/backend
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
python main.py
```
✅ Backend disponible en: http://localhost:8000
📖 Documentación API: http://localhost:8000/docs

### 2. Flutter App (Terminal 2)  
```bash
cd amigo2/talking_assistant
flutter pub get
flutter run
```

## 🐳 Con Docker (Servicios Reales)

```bash
cd amigo2
docker-compose up --build
```

**Servicios:**
- 🌐 Backend: http://localhost:8000
- 🎤 Whisper: http://localhost:8001  
- 🧠 Gemma: http://localhost:8002
- 🔊 TTS: http://localhost:8003

## 📱 Configuración Flutter para Dispositivo Real

En `lib/services/backend_service.dart`:
```dart
// Cambiar IP por la de tu computadora
static const String _baseUrl = 'http://192.168.1.XXX:8000';
```

Para encontrar tu IP:
```bash
# Windows
ipconfig
# Linux/Mac  
ifconfig
```

## 🧪 Testing

### Test Backend
```bash
curl http://localhost:8000/health
```

### Test Chat
```bash
curl -X POST http://localhost:8000/llm/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hola"}'
```

## 🎯 Flujo de Testing en App

1. **Abrir app** → Ver personaje amarillo
2. **Tocar personaje o botón azul** → Inicia grabación (círculo rojo)
3. **Hablar algo** → "Hola, ¿cómo estás?"
4. **Tocar de nuevo** → Procesa y responde
5. **Escuchar respuesta** → Personaje habla y mueve boca

## ⚠️ Problemas Comunes

### App no conecta al backend
- ✅ Verificar que backend esté ejecutándose
- ✅ Verificar IP correcta en Flutter
- ✅ Verificar firewall/antivirus

### Permisos de micrófono
- ✅ Permitir permisos en dispositivo Android
- ✅ Para emulador, verificar que tenga micrófono habilitado

### Docker no funciona
- ✅ Verificar Docker Desktop ejecutándose
- ✅ Suficiente RAM (8GB recomendado)
- ✅ `docker-compose --version`

## 🎉 ¡Listo para desarrollar!

El proyecto incluye:
- ✅ Flutter App completa con UI animada
- ✅ Backend FastAPI con simulaciones
- ✅ Servicios Docker opcionales
- ✅ Documentación completa
- ✅ Tests básicos