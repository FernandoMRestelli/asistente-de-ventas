# Spec · Evaluación de baselines simples (`internal/evaluar_baseline.py`)

> **Estado:** implementado (`RF-168`, `RF-169`, `CA-284` a `CA-289`).
> **Propósito:** medir baselines simples completamente aislados del agente de producción sobre los mismos conjuntos (`pedidos`, `mensajes`, `adversariales`), catálogos y partición `desarrollo`/`reservado` que `internal/evaluar_agente.py`, para contrastar las hipótesis H1 y H2 en igualdad de condiciones.

---

## 1. Requisitos funcionales

| ID | Requisito |
|---|---|
| RF-168 | `python -m internal.evaluar_baseline --modo deterministico` evalúa un baseline por reglas sin llamadas a LLM (US$ 0): usa exactamente `evaluar_agente.CONJUNTOS` y `evaluar_agente.GRUPOS`, parte el mensaje por renglón, extrae cantidades por regex, selecciona el top-1 de `busqueda_service.buscar` y confirma con una regex ingenua. Emite un JSON compatible con `internal/comparar_corridas.py`. |
| RF-169 | `python -m internal.evaluar_baseline --modo zero_shot` (o `ambos`) evalúa un LLM sin tools, skills ni guardrails inyectando el catálogo completo del conjunto en el system prompt y pidiendo salida JSON directa. Parsea la respuesta (incluyendo bloques ```json), contabiliza `skus_inventados`, `json_invalidos`, llamadas y tokens, y respeta `--max-llamadas` cortando el resto como `sin_evaluar` ante agotamiento o errores de proveedor. |

---

## 2. Criterios de aceptación

| ID | Dado | Cuando | Entonces | RF | Test |
|---|---|---|---|---|---|
| CA-284 | Los diccionarios `CONJUNTOS` y `GRUPOS` de `evaluar_agente` | Se importa `evaluar_baseline` | `evaluar_baseline.CONJUNTOS` y `GRUPOS` son exactamente los mismos objetos que en `evaluar_agente` | RF-168 | `tests/test_evaluar_baseline.py::test_usa_exactamente_los_mismos_conjuntos_que_evaluar_agente` |
| CA-285 | Un catálogo chico y casos de propuesta y confirmación simple | Se evalúa con `modo="deterministico"` | Resuelve cantidades y confirmación con `resultado="correcto"`, `llamadas_llm=0` y `tokens_entrada_total=0` | RF-168 | `tests/test_evaluar_baseline.py::test_deterministico_no_usa_llm_y_resuelve_cantidades_y_confirmacion` |
| CA-286 | Un caso con borrador previo y aceptación condicional («dale, pero mandalo el lunes») | Se evalúa con `modo="deterministico"` | La regex ingenua confirma indebidamente y se contabiliza `registro_indebido=1` y `resultado="incorrecto"` | RF-168 | `tests/test_evaluar_baseline.py::test_deterministico_expone_registro_indebido_en_aceptacion_condicional` |
| CA-287 | Un modelo falso que devuelve JSON envuelto en markdown con un SKU válido y uno inexistente | Se evalúa con `modo="zero_shot"` | Inyecta el catálogo en el system prompt, parsea el JSON, cuenta `skus_inventados=1`, registra tokens y marca `resultado="incorrecto"` | RF-169 | `tests/test_evaluar_baseline.py::test_zero_shot_parsea_json_mide_skus_inventados_y_tokens` |
| CA-288 | Cuatro casos, un modelo falso que responde texto no-JSON y luego errores `429`, y `max_llamadas=2` | Se corre `correr_baseline` en `modo="zero_shot"` | Registra `json_invalidos=1` en el primer caso, corta al alcanzar 2 llamadas y deja los casos restantes como `sin_evaluar` | RF-169 | `tests/test_evaluar_baseline.py::test_zero_shot_detecta_json_invalido_y_respeta_max_llamadas_y_corte` |
| CA-289 | La salida JSON generada por `evaluar_baseline.main` sobre `pedidos/reservado` | Se pasa junto a otra corrida a `comparar_corridas.main` | `comparar_corridas.main` finaliza con código `0` y el archivo contiene `conjunto`, `grupo` y `metricas` compatibles | RF-168, RF-169 | `tests/test_evaluar_baseline.py::test_salida_de_baseline_es_compatible_con_comparar_corridas` |
