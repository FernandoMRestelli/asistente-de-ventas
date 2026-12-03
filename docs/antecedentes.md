# Revisión de antecedentes — Norma Agentic AI

> **Objetivo:** resumir el estado del arte en **mercado** y **literatura académica** para la toma de pedidos mayoristas desde mensajes informales multimodales, y explicitar qué adopta Norma y en qué se diferencia.
> **Control de fuentes:** cada producto incluye su sitio oficial y cada trabajo académico fue verificado por DOI de arXiv (`10.48550/arXiv.<id>`) contra OpenAlex y su fuente primaria. Solo se citan métricas presentes en los artículos originales.

---

## 1. Antecedentes de mercado

En distribución mayorista (perfumería, alimentos, consumo masivo), el canal cotidiano sigue siendo el chat informal (mensajes sueltos, audios y fotos de listas manuscritas). Las soluciones existentes se agrupan en tres categorías:

| Categoría | Referentes | Cómo resuelven el pedido | Limitación frente al caso de una distribuidora PyME |
|---|---|---|---|
| **ERPs y portales B2B de autogestión** | [Odoo](https://www.odoo.com/), [Tango Gestión](https://www.axoft.com/) y portales mayoristas web | El cliente ingresa a una web, busca en un catálogo estructurado y arma el carrito manualmente | Alta fricción de adopción: los comercios minoristas prefieren enviar una foto o audio por chat antes que cargar 15–30 SKUs en un formulario |
| **Plataformas de bots por flujos y menús** | [Botmaker](https://botmaker.com/es/) (LatAm/Argentina) y plataformas de mensajería con árboles de decisión | Flujos guiados, menús numerados o FAQs sobre WhatsApp/Telegram | No toleran listas largas en lenguaje natural, abreviaturas del rubro, cambios de cantidad a mitad de conversación ni fotos manuscritas |
| **Comercio conversacional B2B con IA** | [Yalo](https://www.yalo.ai/) (CPG/distribuidoras en LatAm), [Choco](https://choco.com/) (*OrderAgent* para distribuidoras de alimentos: WhatsApp, email, PDF, notas manuscritas e integración con ERP) | Capturan pedidos no estructurados con IA y los inyectan al ERP de la distribuidora | Están diseñadas para grandes distribuidoras con integraciones ERP complejas y licencias enterprise; no resuelven la realidad de una PyME que opera con planillas (Google Sheets) y necesita transparencia de costo por pedido |

**Brecha que cubre Norma:** combina la flexibilidad de entrada multimodal informal (texto, audio y foto manuscrita) con una infraestructura liviana pensada para una PyME (catálogo y pedidos en Google Sheets/CSV + dashboard operativo), **validación determinística en backend** (ninguna orden se registra sin aceptación verificada y stock revalidado) y costo acotado (~US$ 0,002 por pedido de texto y ~US$ 0,015 por foto manuscrita).

---

## 2. Estado del arte en literatura académica

Se relevan seis trabajos de referencia alineados con los pilares técnicos de Norma: agentes con herramientas, *product matching*, guardrails en tiempo de ejecución, evaluación de consistencia y lectura OCR con modelos multimodales.

| Área | Trabajo (verificado por DOI) | Método y métricas / hallazgos clave | Qué adopta o contrasta Norma |
|---|---|---|---|
| **Agentes con tools** | **Yao et al. (ICLR 2023)**, *ReAct: Synergizing Reasoning and Acting in Language Models* — [arXiv:2210.03629](https://arxiv.org/abs/2210.03629) | Intercala trazas de razonamiento (`Thought`) con llamadas a herramientas externas (`Action`/`Observation`). Reduce alucinaciones frente a *Chain-of-Thought* puro en QA y supera baselines de aprendizaje por refuerzo en entornos interactivos (*ALFWorld*, *WebShop*) | Base del loop LangGraph de Norma: el LLM nunca contesta sobre catálogo o stock de memoria, sino a través de tools con contratos explícitos (`search_products`, `buscar_renglones`, `check_stock`) |
| **Product / Entity Matching (PLMs)** | **Li et al. (PVLDB 2021)**, *Deep Entity Matching with Pre-Trained Language Models* (**Ditto**) — [arXiv:2004.00584](https://arxiv.org/abs/2004.00584) | Formula el *entity matching* como clasificación de pares de secuencias con Transformers preentrenados (BERT/RoBERTa) + inyección de conocimiento de dominio y *data augmentation*. Mejora el F1 hasta en **29 %** frente a métodos previos usando como máximo la mitad de datos etiquetados | Valida el peso de la **inyección de conocimiento de dominio** (en Norma: abreviaturas, sinónimos, medidas, envases y tonos en `busqueda_service.py`), logrando `recall@3 = 0,943` y `MRR = 0,945` sin necesidad de entrenar un modelo ni mantener embeddings |
| **Product Matching con LLMs** | **Peeters, Steiner & Bizer (2023)**, *Entity Matching using Large Language Models* — [arXiv:2310.11244](https://arxiv.org/abs/2310.11244) | Evalúa LLMs en *zero-shot* y *few-shot* sobre catálogos de productos (*WDC Products*, *Abt-Buy*, *Walmart-Amazon*). Muestra que los PLMs ajustados sufren caídas fuertes de F1 ante productos no vistos (*out-of-distribution*), mientras que los LLMs generalizan mejor, aunque son sensibles al diseño del prompt | Justifica nuestra arquitectura híbrida: búsqueda léxica/tolerante determinística para acotar candidatos del catálogo (~400 SKUs) + LLM para desambiguar contexto y lenguaje informal, evitando inyectar todo el catálogo en el prompt (como evidenció nuestro baseline *zero-shot*: 43,8 % vs. 93,2 %) |
| **Guardrails en tiempo de ejecución** | **Rebedea et al. (EMNLP 2023)**, *NeMo Guardrails: A Toolkit for Controllable and Safe LLM Applications with Programmable Rails* — [arXiv:2310.10501](https://arxiv.org/abs/2310.10501) | Propone una capa independiente del modelo con *rails* programables de entrada, diálogo, recuperación y salida para mitigar alucinaciones, derivas fuera de tema e inyección de prompt sin reentrenar el modelo | Fundamento directo de `internal/agent/guardrails.py` y `evidencia.py`: verificadores determinísticos de SKU visto, precio/medida, estilo, off-topic y confirmación en backend (0 registros indebidos en 336 corridas; además, por construcción, la evidencia y `armar_pedido` impiden registrar un SKU inexistente) |
| **Evaluación de agentes de negocio** | **Yao et al. (2024)**, *τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains* — [arXiv:2406.12045](https://arxiv.org/abs/2406.12045) | Evalúa agentes conversacionales con tools en dominios reales (*retail*, *airline*) verificando el estado final de la base y el cumplimiento de políticas. Introduce la métrica **pass^k** (consistencia a través de *k* corridas). Muestra que modelos de frontera (GPT-4o) fallan en más del 50 % de las tareas y caen a pass^8 < 25 % en *retail* | Inspiración directa de `internal/evaluar_agente.py`: evaluación sobre estado final (borrador/orden real), repeticiones por caso con métrica de consistencia (`casos_firmes_pct`), partición `desarrollo`/`reservado` y set `adversariales` |
| **OCR y manuscritos con VLMs** | **Liu et al. (2024)**, *OCRBench: On the Hidden Mystery of OCR in Large Multimodal Models* — [arXiv:2305.07895](https://arxiv.org/abs/2305.07895) | Benchmark sobre 29 datasets que evalúa reconocimiento de texto, *Document VQA* y extracción de información clave (*KIE*) en modelos multimodales grandes. Evidencia debilidades en escritura manuscrita compleja, dependencia excesiva de *priors* semánticos y brecha entre modelos | Respalda nuestro benchmark propio de pedidos manuscritos (`docs/benchmark-manuscritos/README.md`): los VLMs locales pequeños (2B–9B) quedan en S = 0,46–0,56 (con fallos de JSON), mientras que un modelo de API con `VISION_MARCAS` alcanza S = 0,95 en el reservado |

---

## 3. Síntesis: posicionamiento de Norma

| Dimensión | Enfoque típico en mercado / literatura | Decisión en Norma |
|---|---|---|
| **Interfaz de entrada** | Formulario web B2B o bot de menú rígido | Chat libre por Telegram: texto, audio y foto manuscrita |
| **Retrieval sobre catálogo** | Embeddings densos o catálogo completo en prompt | Búsqueda tolerante determinística de dominio (`recall@3 = 0,943`, costo US$ 0) + precarga renglón a renglón |
| **Control de errores y seguridad** | Confiar en el prompt del LLM | Reglas programables en backend: evidencia de SKU, guardrails de salida y aceptación verificada antes de registrar |
| **Evaluación** | Pruebas manuales o *pass@1* en un solo set | 3 sets (`pedidos`, `mensajes`, `adversariales`) con partición `desarrollo`/`reservado`, 3 repeticiones, baselines (determinístico y *zero-shot*) y benchmark congelado de manuscritos |
| **Operación y costo** | Integración ERP pesada o licencias enterprise | Google Sheets / CSV + dashboard propio + SQLite, ~US$ 0,002/pedido de texto y ~US$ 0,015/foto |
