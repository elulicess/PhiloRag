from pydantic import BaseModel, Field
from typing import List, Optional

class Referencia(BaseModel):
    autor: str
    obra: str
    fragmento_citado: str
    tipo_fuente: str = Field(description="primaria o secundaria")

class RespuestaEstructurada(BaseModel):
    analisis_visual: Optional[str] = Field(description="Descripción semántica de la imagen si aplica")
    argumentacion: str = Field(description="Desarrollo filosófico lógico")
    citas: List[Referencia]
    conclusion: str
    confianza: float = Field(description="Nivel de certeza del 0 al 1")