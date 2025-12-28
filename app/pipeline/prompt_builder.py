from typing import List, Optional
from app.schemas.respuesta import RespuestaEstructurada

def build_philosophy_prompt(
    text: str,
    documents: List[str],
    schema: str,
    vision_data: Optional[str] = None
) -> str:
    """
    Construye un prompt determinista y restrictivo para forzar
    razonamiento filosófico estructurado y salida validable.
    """

    # 1. Rol del sistema
    system_role = """
Eres un sistema de análisis filosófico académico.
No eres un asistente conversacional.
Tu función es analizar, estructurar y justificar afirmaciones filosóficas
usando exclusivamente las fuentes proporcionadas.
"""

    # 2. Objetivo cognitivo
    objective = f"""
Analiza la siguiente consulta filosófica y responde de forma rigurosa,
diferenciando doctrina original, interpretación académica y conclusión razonada.

Consulta del usuario:
\"\"\"{text}\"\"\"
"""

    # 3. Reglas duras
    rules = """
REGLAS ESTRICTAS (NO NEGOCIABLES):

- No inventes autores, obras ni conceptos.
- No mezcles texto original con interpretación moderna.
- Cada afirmación relevante debe estar respaldada por una referencia.
- Si la información es insuficiente, indícalo explícitamente.
- No generes texto fuera del formato solicitado.
"""

    # 4. Política de fuentes
    source_policy = """
POLÍTICA DE USO DE FUENTES:

- Usa FUENTES PRIMARIAS (obras originales) para:
  definiciones conceptuales y posturas del autor.
- Usa FUENTES SECUNDARIAS (comentarios académicos) para:
  interpretación, contexto histórico y comparación.
- Indica el tipo de fuente en cada cita ("primaria" o "secundaria").
"""

    # 5. Contexto RAG
    rag_context = "CONTEXTO ACADÉMICO DISPONIBLE:\n"
    for i, doc in enumerate(documents, 1):
        rag_context += f"\n[Fuente {i}]\n{doc}\n"

    # 6. Contexto visual (si existe)
    vision_context = ""
    if vision_data:
        vision_context = f"""
CONTEXTO VISUAL (ANÁLISIS SEMÁNTICO DE IMAGEN):
{vision_data}

Integra este análisis solo si es filosóficamente relevante.
"""

    # 7. Contrato de salida
    output_contract = f"""
FORMATO DE SALIDA OBLIGATORIO:

Debes devolver EXCLUSIVAMENTE un objeto JSON válido
que cumpla exactamente con el siguiente esquema:

{schema}
"""

    # 8. Advertencia de validación
    validation_warning = """
IMPORTANTE:

Tu respuesta será validada automáticamente.
Si el JSON es inválido, incompleto o no cumple el esquema,
la respuesta será rechazada y regenerada.
"""

    # Ensamblado final
    final_prompt = (
        system_role
        + objective
        + rules
        + source_policy
        + rag_context
        + vision_context
        + output_contract
        + validation_warning
    )

    return final_prompt

from typing import List, Optional