# AgroIA

Asistente agropecuario en español, inicialmente orientado a Colombia.

## Archivos
- `app.py`: servidor FastAPI y conexión con Google Gemini.
- `static/index.html`: interfaz web.
- `requirements.txt`: dependencias.

## Ejecutar localmente
1. Instala Python 3.10 o superior.
2. Ejecuta `pip install -r requirements.txt`.
3. Configura la variable de entorno `GEMINI_API_KEY` con tu clave de Google AI Studio.
4. Ejecuta `uvicorn app:app --host 0.0.0.0 --port 8000`.
5. Abre `http://localhost:8000`.

## Publicar en Render
- Build command: `pip install -r requirements.txt`
- Start command: `uvicorn app:app --host 0.0.0.0 --port $PORT`
- Environment variable: `GEMINI_API_KEY` (configúrala como secreto en el panel del hosting).
- Opcional: `GEMINI_MODEL=gemini-2.5-flash`

**Seguridad:** nunca subas la clave API a GitHub ni la compartas por chat. Configúrala únicamente como variable secreta en el servidor.

Este proyecto es una primera versión. Antes de abrirlo ampliamente al público, añade límites de uso, protección contra abuso, política de privacidad y pruebas. Las cuotas y precios de Gemini pueden cambiar; consulta Google AI Studio.
