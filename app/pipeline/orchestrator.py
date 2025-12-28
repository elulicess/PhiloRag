from app.pipeline.prompt_builder import build_philosophy_prompt
from app.pipeline.rag import get_philosophical_context
from app.pipeline.validator import validate_output
from app.schemas.respuesta import RespuestaEstructurada
from app.vision.vision_pipeline import analyze_image


class Orchestrator:
    def __init__(self, llm_service):
        self.llm = llm_service

    async def process_request(
        self,
        user_text: str,
        image_bytes: bytes | None = None
    ):
        vision_context = ""

        if image_bytes:
            vision_context = await analyze_image(image_bytes)

        intent = detect_intent(user_text, vision_context) # type: ignore

        documents = await get_philosophical_context(
            query=f"{user_text} {vision_context}",
            intent=intent
        )

        final_prompt = build_philosophy_prompt(
            text=user_text,
            vision_data=vision_context,
            documents=documents,
            schema=RespuestaEstructurada.schema_json()
        )

        raw_response = await self.llm.generate(final_prompt)

        validated_data, has_error = await validate_output(
            raw_response,
            RespuestaEstructurada
        )

        if has_error:
            raise Exception("Respuesta inválida")

        return validated_data
        return validated_data