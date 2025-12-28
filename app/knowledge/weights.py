from enum import Enum
from typing import Dict, Any

class SourceType(Enum):
    PRIMARY = "primaria"       # Textos originales (ej. Kant, Hegel)
    SECONDARY = "secundaria"   # Comentarios, papers, diccionarios académicos
    TERTIARY = "terciaria"     # Divulgación, resúmenes, enciclopedias generales

class WeightEngine:
    """
    Gestiona la jerarquía de autoridad del conocimiento.
    """
    
    # Pesos base por tipo de fuente
    BASE_WEIGHTS = {
        SourceType.PRIMARY: 1.0,
        SourceType.SECONDARY: 0.6,
        SourceType.TERTIARY: 0.3
    }

    @classmethod
    def calculate_relevance(cls, source_type: SourceType, intent: str, confidence: float) -> float:
        """
        Calcula el peso final de un fragmento de texto basado en la intención.
        """
        weight = cls.BASE_WEIGHTS.get(source_type, 0.1)

        # Ajuste dinámico según la intención del usuario
        if intent == "definicion_tecnica":
            # Si el usuario quiere rigor, la fuente primaria es casi absoluta
            if source_type == SourceType.PRIMARY:
                weight *= 1.2
        
        elif intent == "contexto_historico":
            # Para historia, las fuentes secundarias suben de valor
            if source_type == SourceType.SECONDARY:
                weight *= 1.5

        # Multiplicador por confianza del vector (distancia en FAISS/Chroma)
        return round(weight * confidence, 2)

    @classmethod
    def get_priority_rules(cls) -> str:
        """
        Devuelve las reglas en lenguaje natural para el Prompt Builder.
        """
        return """
        1. Prioridad Absoluta: Si hay conflicto, la Fuente Primaria invalida la Secundaria.
        2. Complementariedad: Usa fuentes secundarias solo para clarificar terminología o dar contexto histórico.
        3. Citación: Es obligatorio citar la obra original si el concepto proviene de una Fuente Primaria.
        """
    
    def query(
        self,
        query_text: str,
        n_results: int = 10
    ) -> List[Dict[str, Any]]:
        """
        Recupera fragmentos relevantes con metadata completa.
        """
        results = self.collection.query(
            query_texts=[query_text],
            n_results=n_results,
            include=["documents", "metadatas", "distances"]
        )

        documents = []
        for i in range(len(results["documents"][0])):
            documents.append({
                "text": results["documents"][0][i],
                "metadata": results["metadatas"][0][i],
                "confidence": 1 - results["distances"][0][i]
            })

        return documents
