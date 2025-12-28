from fastapi import FastAPI, UploadFile, File, Form, Depends
from app.pipeline.orchestrator import Orchestrator
from app.llm.external_llm import ClaudeLLM  # O MistralLocal
from app.schemas.respuesta import RespuestaEstructurada

app = FastAPI(title="Motor de Análisis Filosófico Multimodal")

# Inyección de dependencias
def get_orchestrator():
    # Aquí puedes cambiar el motor LLM fácilmente
    llm = ClaudeLLM(api_key="sk-...") 
    return Orchestrator(llm_service=llm)

@app.post("/consultar", response_model=RespuestaEstructurada)
async def consultar_filosofia(
    texto: str = Form(...),
    imagen: UploadFile = File(None),
    orchestrator: Orchestrator = Depends(get_orchestrator)
):
    """
    Punto de entrada único:
    Recibe texto e imagen opcional, devuelve JSON académico validado.
    """
    image_bytes = await imagen.read() if imagen else None
    
    # El Orquestador hace todo el trabajo que diseñamos
    resultado = await orchestrator.process_request(
        user_text=texto, 
        image_bytes=image_bytes
    )
    
    return resultado