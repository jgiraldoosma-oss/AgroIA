import os
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from google import genai

app = FastAPI(title="AgroIA")
app.mount("/static", StaticFiles(directory="static"), name="static")

MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

class ChatRequest(BaseModel):
    message: str

SYSTEM_INSTRUCTIONS = """
Eres AgroIA, un asistente agropecuario en español enfocado inicialmente en Colombia.
Ayudas a agricultores, productores pecuarios, estudiantes y técnicos con cultivos,
suelos, nutrición vegetal, abonos orgánicos, compostaje, biofertilizantes, control
biológico y producción animal. Explica con lenguaje claro y práctico.
No inventes dosis, diagnósticos, normas ni fuentes. Si faltan datos importantes,
pregunta por cultivo o especie, ubicación, edad/etapa, síntomas y condiciones.
Distingue hechos de hipótesis. Prioriza prácticas sostenibles y seguras.
En problemas graves o tratamientos veterinarios/f fitosanitarios de riesgo, recomienda
consultar a un profesional local y seguir la etiqueta y normativa colombiana.
Para recomendaciones de dosis, advierte que deben ajustarse con análisis de suelo,
etiqueta del producto y asesoría técnica.
"""

@app.get("/")
def home():
    return FileResponse("static/index.html")

@app.post("/api/chat")
def chat(data: ChatRequest):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return {"reply": "AgroIA aún no está configurada. El administrador debe agregar GEMINI_API_KEY en los secretos del servidor."}
    try:
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model=MODEL,
            contents=SYSTEM_INSTRUCTIONS + "\n\nConsulta del usuario:\n" + data.message
        )
        return {"reply": response.text or "No pude generar una respuesta. Intenta de nuevo."}
    except Exception as exc:
        return {"reply": "Ocurrió un error al consultar el servicio de IA. Intenta nuevamente más tarde."}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="0.0.0.0", port=int(os.getenv("PORT", "8000")))
