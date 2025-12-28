from app.vision.detector import detect_objects
from app.vision.clip_encoder import encode_image_to_concepts

async def analyze_image(image_bytes: bytes) -> str:
    """
    Analiza una imagen y devuelve una descripción semántica
    neutral y no filosófica para ser usada por el LLM.
    """

    # 1. Detección objetiva (YOLO / OpenCV)
    detected_objects = await detect_objects(image_bytes)
    # Ejemplo: ["persona", "roca", "montaña"]

    # 2. Inferencia semántica (CLIP)
    semantic_concepts = await encode_image_to_concepts(
        image_bytes,
        candidate_labels=[
            "esfuerzo",
            "repetición",
            "castigo",
            "aislamiento",
            "equilibrio",
            "conflicto",
            "orden",
            "caos"
        ]
    )
    # Ejemplo: ["esfuerzo", "repetición"]

    # 3. Heurística simple (NO interpretación)
    tone = infer_visual_tone(detected_objects, semantic_concepts)

    # 4. Construcción del contexto textual
    vision_context = f"""
Elementos visuales detectados: {", ".join(detected_objects) if detected_objects else "no identificables"}
Acciones o relaciones visuales inferidas: {tone.get("acciones")}
Tono visual estimado: {tone.get("tono")}
Conceptos simbólicos candidatos (no interpretados): {", ".join(semantic_concepts)}
Nivel de confianza visual: {tone.get("confianza")}
"""

    return vision_context.strip()

def infer_visual_tone(objects, concepts):
    """
    Inferencias suaves basadas en co-ocurrencia.
    NO filosóficas, solo descriptivas.
    """

    acciones = []
    tono = "neutral"
    confianza = "media"

    if "persona" in objects and "roca" in objects:
        acciones.append("interacción física con objeto pesado")

    if "repetición" in concepts or "esfuerzo" in concepts:
        tono = "tensión o esfuerzo prolongado"
        confianza = "alta"

    return {
        "acciones": ", ".join(acciones) if acciones else "no claras",
        "tono": tono,
        "confianza": confianza
    }
