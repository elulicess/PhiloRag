🇺🇸 README (English)
Abstract

PhiloRAG is an open academic tool for multimodal philosophical analysis (text + image) built on a Controlled Reasoning architecture. It mitigates LLM hallucination by subordinating vector similarity to academic authority, prioritizing primary sources and canonical texts.

Core Thesis

Fluency is not reliability. Epistemic authority must be computable.

Design Principles

Cognitive Decoupling: perception (vision) and reasoning (language) operate on separate layers.

Primary Source Sovereignty: a WeightEngine enforces canonical precedence.

Structural Determinism: all outputs are validated against strict schemas.

Zero-Trust LLM: generation, retrieval, and validation are independent processes.

Architecture (High-Level)

storage/: corpus indexed with academic metadata.

knowledge/: ontology and weight engine.

vision/: factual visual extraction without interpretation.

pipeline/: orchestration, ontological expansion, validation.

app/: FastAPI entry point.

Language Policy

The system is bilingual (ES/EN). It does not assume full equivalence between translated concepts. All translations are treated as interpretive hypotheses, preserving original texts.

License & Usage

Intended for research and education. Not designed for unreviewed commercial deployment.