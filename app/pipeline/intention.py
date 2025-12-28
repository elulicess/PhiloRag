from enum import Enum
from typing import Optional

class IntentType(str, Enum):
    DEFINICION_TECNICA = "definicion_tecnica"
    CONTEXTO_HISTORICO = "contexto_historico"
    DEBATE_FILOSOFICO = "debate_filosofico"
    CRITICA = "critica"
    ANALISIS_VISUAL = "analisis_visual"
    COMPARACION = "comparacion"
    EXPLORATORIA = "exploratoria"
    
    
    @staticmethod
    def detect_intent(user_text: str, vision_context: Optional[str] = None) -> "IntentType":
        text = (user_text or "").lower()
        vision = (vision_context or "").lower()

        if "por qué" in text or "why" in text:
            return IntentType.DEBATE_FILOSOFICO

        # 1. Prioridad absoluta: análisis visual
        if vision and any(
            kw in text for kw in ["imagen", "representa", "simboliza", "qué vemos", "analiza la imagen"]
        ):
            return IntentType.ANALISIS_VISUAL

        # 2. Definición técnica (rigor máximo)
        if any(
            kw in text for kw in ["qué es", "define", "definición", "significado de", "concepto de"]
        ):
            return IntentType.DEFINICION_TECNICA

        # 3. Contexto histórico / interpretativo
        if any(
            kw in text for kw in ["contexto", "históricamente", "cómo surge", "evolución de", "interpretación"]
        ):
            return IntentType.CONTEXTO_HISTORICO

        # 4. Comparación explícita
        if any(
            kw in text for kw in ["comparar", "diferencia entre", "vs", "en contraste con"]
        ):
            return IntentType.COMPARACION

        # 5. Crítica o cuestionamiento
        if any(
            kw in text for kw in ["critica", "problema", "limitación", "objeción", "fallo"]
        ):
            return IntentType.CRITICA

        # 6. Debate filosófico abierto
        if any(
            kw in text for kw in ["opinión", "debate", "es correcto", "es válido", "qué piensas"]
        ):
            return IntentType.DEBATE_FILOSOFICO

        # 7. Fallback controlado
        return IntentType.EXPLORATORIA
