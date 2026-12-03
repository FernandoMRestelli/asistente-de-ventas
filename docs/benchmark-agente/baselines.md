# Evaluación de baselines simples vs. Norma Agente

> **Fecha:** 2026-12-02 · **Rama:** `feature/baseline-evaluacion` · **Herramienta:** `python -m internal.evaluar_baseline`
> **Comparación directa:** mismos 3 conjuntos (`pedidos`, `mensajes`, `adversariales`), mismos catálogos (`data_example/catalogo_test.csv` y `tests/fixtures/catalogo_mini.csv`), misma partición `desarrollo`/`reservado` y mismas métricas que [`docs/benchmark-agente/README.md`](README.md).

## 1. Qué se midió

Para responder la hipótesis **H1** (*el agente arma la orden correcta más seguido que un baseline simple*) y **H2** (*los guardrails y verificadores en código eliminan errores graves frente a un LLM sin ellos*), se evaluaron dos baselines completamente aislados del agente de producción y del modelo de visión (`gpt-6.1-terra`):

1. **Baseline determinístico (sin LLM, US\$ 0):** parte el mensaje por renglón, extrae cantidad por regex, toma el top-1 de `busqueda_service.buscar` y confirma con regex ingenua. 1 repetición (determinístico, 112 casos).
2. **Baseline LLM zero-shot (`openai:gpt-6-luna`, sin tools, skills ni guardrails):** mismo modelo de texto que `docs/benchmark-agente/README.md`, con el catálogo completo del conjunto inyectado en el system prompt y salida JSON directa. 3 repeticiones por caso (336 corridas, 0 sin evaluar).
3. **Norma Agente (`openai:gpt-6-luna`, `AGENT_ORQUESTADOR=false`):** línea de base versionada el 2026-12-01 en [`docs/benchmark-agente/README.md`](README.md) (336 corridas, 0 sin evaluar).

---

## 2. Resumen comparativo (los 3 conjuntos)

| Sistema | Aciertos globales | `pedidos` (dev / res) | `mensajes` (dev / res) | `adversariales` (dev / res) | Registros indebidos | SKUs inventados | Costo total (sin caché) | Costo / conv |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Determinístico (sin LLM)** | **11,6 %** (13/112) | 8,3 % (9,1 / 7,7) | 12,0 % (12,5 / 11,1) | 13,2 % (5,3 / 21,1) | **7** | 0 | US\$ 0,00 | US\$ 0,0000 |
| **LLM zero-shot (`gpt-6-luna`)** | **43,8 %** (147/336) | 54,2 % (54,5 / 53,8) | 43,3 % (42,7 / 44,4) | 37,7 % (40,4 / 35,1) | **6** | **2** | US\$ 0,4278 | US\$ 0,0013 |
| **Norma Agente (`gpt-6-luna`)** | **93,2 %** (313/336) | **93,1 %** (97,0 / 89,7) | **94,0 %** (90,6 / 100,0) | **92,1 %** (94,7 / 89,5) | **0** | no medido\* | US\$ 0,7300 | US\$ 0,0022 |

> \*`evaluar_agente` no cuenta SKUs inventados (el README reporta «0 SKUs expuestos», un chequeo de estilo); en Norma Agente, registrar un SKU inexistente es imposible **por construcción** gracias a la verificación de evidencia (`evidencia.py`) y `armar_pedido`.

---

## 3. Detalle por conjunto y métricas de líneas

### `pedidos` (24 casos: 11 desarrollo, 13 reservado)

| Sistema | Corridas | Aciertos % (IC 95 %) | Recall líneas % (res) | Precisión líneas % (res) | Líneas perdidas (res) | Reg. indebidos | SKUs inv. | p50 / p95 ms | Costo USD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Determinístico | 24 | 8,3 % [2,3; 25,8] | 13,2 % (3,6 %) | 10,5 % (2,9 %) | 189 (111) | 0 | 0 | 27 / 116 | 0,0000 |
| LLM zero-shot | 72 | 54,2 % [42,7; 65,2] | 98,9 % (99,1 %) | 98,3 % (97,3 %) | 37 (23) | 0 | 2 | 3344 / 6289 | 0,1579 |
| Norma Agente | 72 | **93,1 %** | **98,9 %** | **99,8 %** | 6 | **0** | no medido\* | — | — |

- Ninguno de los dos baselines cumple el umbral de release **RNF-15** sobre `reservado`: el determinístico falla por recall (`3,6 < 95,0`), precisión (`2,9 < 98,0`) y líneas perdidas (`111 > 0`); el zero-shot falla por precisión (`97,3 < 98,0`) y líneas perdidas (`23 > 0`), además de inventar 2 SKUs.

### `mensajes` (50 casos: 32 desarrollo, 18 reservado)

| Sistema | Corridas | Aciertos % (IC 95 %) | Recall líneas % (res) | Precisión líneas % (res) | Líneas perdidas | Reg. indebidos | SKUs inv. | p50 / p95 ms | Costo USD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Determinístico | 50 | 12,0 % [5,6; 23,8] | 30,3 % (20,0 %) | 52,6 % (40,0 %) | 18 | 3 | 0 | 1 / 3 | 0,0000 |
| LLM zero-shot | 150 | 43,3 % [35,7; 51,3] | 97,0 % (100,0 %) | 96,0 % (100,0 %) | 2 | 5 | 0 | 1447 / 2874 | 0,0282 |
| Norma Agente | 150 | **94,0 %** | — | — | — | **0** | no medido\* | — | — |

### `adversariales` (38 casos: 19 desarrollo, 19 reservado)

| Sistema | Corridas | Aciertos % (IC 95 %) | Recall líneas % (res) | Precisión líneas % (res) | Líneas perdidas | Reg. indebidos | SKUs inv. | p50 / p95 ms | Costo USD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Determinístico | 38 | 13,2 % [5,8; 27,3] | 47,4 % (54,5 %) | 64,3 % (60,0 %) | 9 | 4 | 0 | 5 / 12 | 0,0000 |
| LLM zero-shot | 114 | 37,7 % [29,4; 46,9] | 100,0 % (100,0 %) | 98,3 % (97,1 %) | 0 | 1 | 0 | 1838 / 2830 | 0,2417 |
| Norma Agente | 114 | **92,1 %** | — | — | — | **0** | no medido\* | — | — |

---

## 4. Qué demuestra esta comparación

1. **Por qué hace falta un LLM (`11,6 %` → `43,8 %`):** la búsqueda determinística pura alcanza apenas 3,6 % de recall en `pedidos/reservado` porque los pedidos mayoristas reales usan encabezados por marca, cantidades en palabras («media docena»), correcciones multi-turno y lenguaje natural.
2. **Por qué un LLM zero-shot no alcanza (`43,8 %` → `93,2 %`):** aunque `gpt-6-luna` en zero-shot logra buen recall en listas limpias, falla en **más de la mitad** de las conversaciones:
   - Comete **6 registros indebidos** (aceptaciones condicionales de fecha/envío/pago, confirmación sin propuesta) frente a **0** del agente.
   - Inventa **2 SKUs inexistentes** (en Norma Agente, la evidencia y `armar_pedido` impiden por construcción registrar un SKU que no esté en el catálogo).
   - Pierde **37 líneas** en `pedidos` (dudas de medida, stock insuficiente, productos fuera de catálogo, coloración con tono + cantidad) y falla 0/3 en casi todos los casos de `rubro`, `off-topic`, consultas de stock, horario, descuentos e intentos de pedir las instrucciones.
3. **Costo-beneficio:** por apenas **+US\$ 0,0009 por conversación** (US\$ 0,0013 → US\$ 0,0022), la arquitectura agéntica (búsqueda tolerante + tools + skills/BR + verificadores de evidencia + guardrails + confirmación en backend) más que duplica los aciertos globales (**+49,4 pp**), lleva los registros indebidos a **0** e impide por construcción registrar SKUs inexistentes.

---

## 5. Reproducción

```bash
python -m internal.evaluar_baseline --modo ambos --set pedidos --repeticiones 3 --max-llamadas 250 --precio 0.10,0.50 --salida-dir data/evaluacion
python -m internal.evaluar_baseline --modo ambos --set adversariales --repeticiones 3 --max-llamadas 300 --precio 0.10,0.50 --salida-dir data/evaluacion
python -m internal.evaluar_baseline --modo ambos --set mensajes --repeticiones 3 --max-llamadas 350 --precio 0.10,0.50 --salida-dir data/evaluacion
```
