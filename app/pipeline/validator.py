import json
from typing import Type, TypeVar, Tuple
from pydantic import BaseModel, ValidationError

T = TypeVar("T", bound=BaseModel)

async def validate_output(
    raw_response: str, 
    schema_class: Type[T], 
    max_retries: int = 2
) -> Tuple[T, bool]:
    """
    Valida la salida del LLM contra un esquema Pydantic.
    Devuelve (ObjetoValidado, HuboError).
    """
    
    # Limpieza básica: a veces los modelos envuelven el JSON en bloques de código ```json
    clean_json = raw_response.strip()
    if "```json" in clean_json:
        clean_json = clean_json.split("```json")[1].split("```")[0].strip()
    elif "```" in clean_json:
        clean_json = clean_json.split("```")[1].split("```")[0].strip()

    try:
        # Intento de parseo
        data = json.loads(clean_json)
        validated_obj = schema_class(**data)
        return validated_obj, False

    except (json.JSONDecodeError, ValidationError) as e:
        # Aquí es donde ocurre la magia de la auto-corrección
        print(f" Fallo de validación: {e}")
        return None, True

async def build_correction_prompt(original_prompt: str, error_msg: str, failed_output: str) -> str:
    """
    Crea un prompt de reintento indicando exactamente qué falló.
    """
    return f"""
HAS COMETIDO UN ERROR DE FORMATO O CONTENIDO.
Tu respuesta anterior no cumple con el esquema de validación.

ERROR DETECTADO:
{error_msg}

TU RESPUESTA FALLIDA:
{failed_output}

INSTRUCCIÓN:
Por favor, genera la respuesta de nuevo corrigiendo el error. 
Asegúrate de que sea exclusivamente un JSON válido.
"""