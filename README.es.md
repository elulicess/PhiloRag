Philo Rag — Manifiesto Y Walkthrough
PhiloRAG — Arquitectura Epistemológica Bilingüe
🇪🇸 README (Español)

Resumen:

PhiloRAG es una herramienta académica abierta para el análisis filosófico multimodal (texto + imagen) basada en una arquitectura de Razonamiento Controlado. El sistema mitiga la alucinación típica de los LLM mediante la subordinación de la similitud estadística a la autoridad académica, priorizando fuentes primarias y canon filosófico.

Tesis Central
La fluidez no equivale a fiabilidad. La autoridad epistemológica debe ser computable.
Principios de Diseño
Desacoplamiento Cognitivo: percepción (visión) y razonamiento (lenguaje) operan en capas independientes.
Soberanía de la Fuente Primaria: un motor de pesos académicos prioriza textos canónicos.
Determinismo Estructural: toda salida es validada contra esquemas estrictos (Pydantic).
Confianza Cero en el LLM: generación, recuperación y validación son procesos separados.
Arquitectura (Alto Nivel)

storage/: corpus indexado con metadatos académicos.

knowledge/: ontología y motor de pesos (WeightEngine).

vision/: extracción de hechos visuales sin interpretación.

pipeline/: orquestador, expansión ontológica y validación.

app/: API FastAPI como punto de entrada único.


Política Lingüística:

El sistema es bilingüe (ES/EN). No asume equivalencia total entre conceptos traducidos. Toda traducción es tratada como hipótesis interpretativa y se conserva el texto original.

Licencia y Uso

Diseñado para investigación, docencia y análisis académico. No orientado a uso comercial sin revisión epistemológica.