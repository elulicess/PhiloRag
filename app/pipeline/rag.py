from app.storage.chroma_client import ChromaClient
from app.knowledge.weights import WeightEngine, SourceType

chroma = ChromaClient()

async def get_philosophical_context(query: str, intent: str):
    raw_docs = chroma.query(query)

    weighted_docs = []
    for doc in raw_docs:
        source_type = SourceType(doc["metadata"]["tipo_fuente"])
        weight = WeightEngine.calculate_relevance(
            source_type=source_type,
            intent=intent,
            confidence=doc["confidence"]
        )
        doc["weight"] = weight
        weighted_docs.append(doc)

    # Orden académico, no vectorial
    weighted_docs.sort(key=lambda x: x["weight"], reverse=True)

    return weighted_docs[:5]
