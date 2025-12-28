from typing import List, Dict, Set

class PhilosophicalOntology:
    """
    Representa el mapa conceptual del sistema.
    Permite la expansión de consultas y detección de contextos.
    """
    
    # Mapa de relaciones (Simplificado)
    # Formato: "Concepto": {"padre": X, "relacionados": [Y], "opuestos": [Z]}
    CONCEPT_GRAPH = {
        "imperativo_categorico": {
            "autor": "Kant",
            "corriente": "Deontología",
            "vinculos": ["ética", "autonomía", "universalidad"],
            "opuestos": ["utilitarismo", "consecuencialismo"]
        },
        "existencialismo": {
            "autores": ["Sartre", "Camus", "Heidegger"],
            "conceptos_clave": ["angustia", "libertad", "absurdo", "esencia"],
            "influencias": ["fenomenología", "Kierkegaard"]
        },
        "dasein": {
            "autor": "Heidegger",
            "vinculos": ["ser", "tiempo", "existencia", "mundo"],
            "contexto": "Fenomenología"
        }
    }

    @classmethod
    def expand_query(cls, concept: str) -> List[str]:
        """
        Dada una palabra clave, devuelve términos relacionados para 
        mejorar la búsqueda en la base vectorial (Query Expansion).
        """
        concept_lower = concept.lower()
        if concept_lower in cls.CONCEPT_GRAPH:
            data = cls.CONCEPT_GRAPH[concept_lower]
            # Combinamos vínculos y autores para una búsqueda RAG más rica
            related = data.get("vinculos", []) + data.get("autores", []) + [data.get("autor", "")]
            return list(filter(None, related))
        return []

    @classmethod
    def get_conflict_warnings(cls, concept_a: str, concept_b: str) -> Optional[str]:
        """
        Detecta si el usuario está mezclando conceptos opuestos 
        para alertar al Prompt Builder.
        """
        # Lógica para detectar si A está en la lista de 'opuestos' de B
        pass