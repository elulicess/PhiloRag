# 🧠 IA FILOSÓFICA MULTIMODAL

## Manifiesto de Arquitectura Epistemológica

**Controlled Reasoning Architecture for Academic-Grade Philosophical Analysis**

---

## Abstract

Este proyecto presenta una arquitectura de **Razonamiento Controlado** para sistemas de IA filosófica multimodal. A diferencia de los enfoques RAG convencionales —que subordinan el conocimiento a la similitud vectorial—, este diseño introduce una **capa epistemológica explícita** compuesta por ontología formal, jerarquía de fuentes y validación estructural activa.

El sistema mitiga la alucinación de los LLMs separando estrictamente **percepción, recuperación, autoridad, generación y validación**, produciendo respuestas **trazables, auditables y académicamente defendibles**.

---

## 1. Problema que se Aborda

Los sistemas actuales de IA aplicada a humanidades presentan fallos estructurales:

* Confunden **relevancia estadística** con **autoridad académica**
* Mezclan percepción visual con interpretación semántica
* Generan texto fluido sin garantías de estructura ni citación
* Carecen de mecanismos internos de autocorrección verificable

Este proyecto parte de una premisa clara:

> **Un LLM no debe ser una autoridad epistemológica, sino un ejecutor bajo supervisión estructural.**

---

## 2. Tesis Central

La fiabilidad en IA filosófica no se logra con modelos más grandes,
sino con **arquitecturas que limiten su libertad cognitiva**.

Este sistema implementa un modelo de **Confianza Cero hacia el LLM**, donde cada etapa del razonamiento es mediada por módulos explícitos de control.

---

## 3. Pilares de la Arquitectura

### 3.1 Desacoplamiento Cognitivo

* **Visión ≠ Interpretación**
* El módulo visual (YOLO + CLIP) **describe hechos**, no significados
* La semántica filosófica se construye únicamente en el pipeline lógico

Resultado:
❌ No hay “filosofía visual automática”
✅ Hay traducción simbólica controlada

---

### 3.2 Soberanía de la Fuente Primaria

Se introduce un **WeightEngine** que redefine el RAG:

* La similitud vectorial es solo una señal
* La **autoridad académica decide el orden final**

Jerarquía explícita:

| Tipo de Fuente                   | Prioridad |
| -------------------------------- | --------- |
| Primaria (obra original)         | Máxima    |
| Secundaria (papers, comentarios) | Media     |
| Terciaria (divulgación)          | Residual  |

Un fragmento de Kant puede prevalecer sobre un blog “más parecido” semánticamente.

---

### 3.3 Determinismo Estructural

La salida del sistema **no es texto libre**.

* Todas las respuestas deben cumplir un **contrato Pydantic**
* El `validator.py` rechaza:

  * JSON inválido
  * Ausencia de citas
  * Estructuras incompletas
* Se activa un ciclo de **autocorrección guiada**

Resultado:
La creatividad del modelo queda subordinada a la forma académica.

---

## 4. Flujo de Control Epistemológico

El sistema sigue el siguiente pipeline lógico:

1. **Recepción de entrada** (texto + imagen opcional)
2. **Análisis visual factual** (sin interpretación)
3. **Detección de intención intelectual**

   * Exégesis
   * Debate
   * Análisis multimodal
4. **Expansión ontológica**

   * Autores
   * Corrientes
   * Conceptos vinculados u opuestos
5. **Recuperación RAG**
6. **Filtrado por autoridad**
7. **Construcción de prompt estructurado**
8. **Generación LLM**
9. **Validación estricta**
10. **Salida académica trazable**

---

## 5. Componentes del Sistema

| Módulo               | Rol Epistemológico           |
| -------------------- | ---------------------------- |
| `orchestrator.py`    | Director del razonamiento    |
| `intention.py`       | Brújula cognitiva            |
| `ontology.py`        | Mapa conceptual              |
| `weights.py`         | Balanza de autoridad         |
| `vision_pipeline.py` | Percepción factual           |
| `chroma_client.py`   | Memoria con jerarquía        |
| `validator.py`       | Juez epistemológico          |
| `prompt_builder.py`  | Formalizador del pensamiento |

---

## 6. Resultado Final

El sistema no **opina**.
El sistema **argumenta bajo reglas**.

Cada respuesta puede ser defendida mediante:

* Autor citado
* Obra identificable
* Fragmento verificable
* Estructura lógica explícita

Esto lo hace adecuado para:

* Educación superior
* Investigación asistida
* Humanidades digitales
* Sistemas IA agénticos con responsabilidad epistémica

---

## 7. Próximos Pasos (Implementación)

La fase de arquitectura está completa.
Para despliegue real:

1. **Dockerización**

   * FastAPI
   * ChromaDB
2. **Poblado del corpus**

   * 5–10 obras primarias iniciales
3. **Tests del Orquestador**

   * Casos multimodales (ej. Sísifo)
4. **Frontend**

   * Visualización diferenciada según intención

---

## 8. Conclusión

Este proyecto demuestra que es posible construir una IA filosófica:

* Sin depender de fe en el modelo
* Sin sacrificar rigor por fluidez
* Sin convertir la estadística en verdad

> **La inteligencia no está en el modelo,
> sino en la arquitectura que lo gobierna.**

---

**Estado del Proyecto:** 🟢 **GOLD MASTER**
**Nivel:** Arquitectura Senior / Research-Grade
**Listo para:** Implementación, defensa técnica o publicación


# PhiloRAG — Epistemological Architecture

🇪🇸 [Leer en Español](README.es.md)  
🇺🇸 [Read in English](README.en.md)

sequenceDiagram
    participant U as User (ES/EN)
    participant O as Orchestrator
    participant G as Bilingual Glossary
    participant R as RAG (Authority Weighted)
    participant V as Validator

    U->>O: Query: "¿Por qué esto no es triste?"
    O->>G: Lookup "triste" -> "sadness/absurd"
    O->>R: Search original sources (Camus - FR/EN/ES)
    R-->>O: Primary Sources (Priority 1.0)
    O->>V: Is the JSON valid? Does it cite the source?
    V-->>U: Final Structured Academic JSON

    Diagrama de Secuencia Epistemológico (Bilingüe)
    sequenceDiagram
participant U as Usuario / User (ES/EN)
participant O as Orchestrator
participant G as Bilingual Ontology & Glossary
participant R as RAG (Authority-Weighted)
participant V as Validator


U->>O: Consulta / Query (Texto + Imagen opcional)
O->>G: Expansión conceptual bilingüe
G-->>O: Conceptos anclados al original
O->>R: Búsqueda en corpus canónico
R-->>O: Fragmentos con pesos académicos
O->>V: Validación estructural y citacional
V-->>U: JSON académico validado

Estado del Proyecto

Gold Master — Arquitectura Cerrada y Documentada

Próximos pasos opcionales:

Dockerización

Indexación del corpus inicial

Tests unitarios del Orchestrator


PhiloRAG no intenta pensar por el humano.
Intenta impedir que la máquina piense sin reglas.