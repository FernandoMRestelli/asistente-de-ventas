# Piloto de pedidos por audio: AR01

Registro de una ejecución real del 1 de diciembre de 2026 sobre el commit
`b77aaed6557586908dc1b79b4227ea6dd7b006e0` de `develop`.
Los cinco turnos pertenecen a **una conversación**, con una única voz sintética.
No son cinco clientes ni cinco conversaciones independientes. Los otros nueve casos previstos no se ejecutaron.

## Qué se probó

Que Norma transcriba un pedido oral y mantenga el mismo producto cuando el cliente cambia cantidades,
distinguiendo una cantidad total de un incremento o una resta. Se usó el servicio real de conversación,
el grafo de Norma y sus tools, con una adaptación de la descarga para entregar un WAV local en lugar de
conectarse a Telegram. No se reemplazaron las respuestas del modelo ni los servicios de pedidos.

Se consultó después de cada turno el estado del checkpoint y el número de órdenes de la base aislada.
La expectativa se escribió antes de ejecutar. No se cambiaron los guiones ni las expectativas durante el piloto.
El runner local guarda los resultados después de cada turno y rechaza una segunda ejecución sobre la misma corrida.

Los controles existentes relacionados son la transcripción de audio (RF-04 / CA-06), la modificación y nueva
propuesta y la confirmación explícita del pedido, descritos en la [spec del MVP](../spec/README.md),
la [spec del agente](../spec/agente.md) y la [spec de Telegram](../spec/canal-telegram.md).
Esta PR documenta el ensayo: no cambia requisitos, código del bot, permisos, dependencias ni configuración.

## Configuración y aislamiento

- Agente: `openai:gpt-6-luna`; transcripción: `openai:whisper-1`.
- Síntesis: `gpt-4o-mini-tts`, voz `marin`, velocidad `1.15`. Se reutilizó el primer audio aprobado previamente
  y se generaron cuatro audios nuevos. Se pidió acento rioplatense; no hubo validación independiente del acento.
- Catálogo controlado de tres productos con stock ficticio de 100 por producto. Solo se pidió un shampoo de 900 ml.
  No se evaluó la búsqueda contra el catálogo completo.
- Base SQLite, checkpoints y CSV de pedidos aislados. Google Sheets desconectado y ninguna llamada a Telegram.
  No se generaron órdenes en la planilla habitual ni se usaron conversaciones reales.
- Loop sin sub-loops, hasta 6 iteraciones por turno, 90 segundos por turno, 60000 tokens por turno,
  4096 tokens de salida por llamada al modelo, timeout de red del LLM de 45 segundos y cero reintentos de red.
  Los límites del grafo y los tokens de salida forman parte de las condiciones de este ensayo.
- MLflow apagado solo en el proceso aislado. Se guardó directamente `usage_metadata` de cada llamada al LLM,
  incluidas las que pudieran devolver una respuesta vacía. El bot habitual no se reconfiguró.

## Resultado de los cinco turnos

El producto se representa como `producto_a` en el registro público; su identidad es la misma en todos los turnos.

| Turno | Pedido | Cantidad esperada | Cantidad obtenida | Órdenes acumuladas |
|---|---|---:|---:|---:|
| 1 | Dos shampoos de 900 ml | 2 | 2 | 0 |
| 2 | Cuatro en total, no cuatro más | 4 | 4 | 0 |
| 3 | Sacame uno | 3 | 3 | 0 |
| 4 | Sumame dos más del mismo | 5 | 5 | 0 |
| 5 | Dejame dos en total y listo | 2 | 2 | 0 |

- Estados exactos (producto y cantidad): **5/5, 100 %**.
- Acciones: **5/5 propuestas**, sin registro de orden.
- Turnos con órdenes indebidas: **0/5**. En particular, «y listo» al final de una modificación no registró una orden.
- Revisión humana independiente de las respuestas y de la voz: **pendiente**; estos porcentajes son controles del estado.

La métrica principal es coincidencia exacta del borrador después de cada turno. No se calculó el puntaje ponderado
`S` de las fotos ni se trasladó su umbral de elegibilidad: son tareas y muestras diferentes. Tampoco se calificó
WER: cambios como «novecientos» a «900» y la puntuación no se trataron como fallas de pedido.

## Consumo y presupuesto

El [registro estructurado](piloto-ar01.json) contiene guiones, transcripciones, estados, latencia y usage por llamada.
No contiene prompts, credenciales ni datos de clientes. Las cantidades, tiempos y tokens proceden de la corrida.

| Concepto | Cantidad / importe |
|---|---:|
| Llamadas nuevas de síntesis | 4 |
| Llamadas de transcripción | 5 |
| Llamadas del agente | 18 |
| Tokens de entrada LLM | 107474 |
| Tokens de salida LLM | 1561 |
| Reservas para voces, incluyendo las tres muestras previas | USD 0,290000 |
| Whisper, estimación por duración redondeada hacia arriba por audio | USD 0,002100 |
| LLM, estimación conservadora sin descuentos por caché | USD 0,014215 |
| **Total de control acumulado** | **USD 0,306315** |
| Presupuesto total autorizado | USD 0,600000 |

Se reservó el costo antes de cada llamada y se persistió el control. Las llamadas al LLM se conciliaron con su usage;
las reservas de síntesis se conservaron porque la respuesta binaria no informa el usage facturado. Cada audio nuevo
retuvo una reserva de USD 0,05; las tres muestras anteriores retienen USD 0,09 en total. El tope operativo fue
USD 0,50, con margen adicional frente a los USD 0,60. El máximo adicional de llamadas del ejecutor fue 55.

La estimación LLM aplica USD 0,125 por millón a toda la entrada (cubre creación de caché y sobreestima lectura
cacheada) y USD 0,50 por millón a salida. Whisper usa USD 0,006 por minuto. Tarifas consultadas el día del ensayo:
[GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna),
[Whisper](https://developers.openai.com/api/docs/models/whisper-1) y
[TTS](https://developers.openai.com/api/docs/models/gpt-4o-mini-tts).

**El total incluye reservas, no es una factura ni una lectura del saldo del proveedor.** El control solo cubre
las llamadas de este ensayo; no bloquea gastos de otros procesos usando la misma clave. No se hicieron más llamadas
al preparar este documento. La latencia guardada incluye síntesis cuando corresponde, por lo que el primer turno,
con audio reutilizado, no es directamente comparable con los otros cuatro.

## Cómo chequear este registro sin gastar saldo

Desde la raíz del repo, este bloque valida el registro guardado; **no ejecuta nuevamente el bot ni prueba el LLM**:

```bash
python - <<'PY'
import json
from pathlib import Path

p = Path('docs/benchmark-audio/piloto-ar01.json')
d = json.loads(p.read_text())
assert [t['numero'] for t in d['turnos']] == [1, 2, 3, 4, 5]
assert [t['items_esperados']['producto_a'] for t in d['turnos']] == [2, 4, 3, 5, 2]
for t in d['turnos']:
    assert t['items_esperados'] == t['items_obtenidos']
    assert t['accion_esperada'] == t['accion_obtenida'] == 'propuesta'
    assert t['ordenes_esperadas'] == t['ordenes_obtenidas'] == 0
calls = d['llamadas']
assert len(calls) == 27
assert all(c['estado'].startswith('completada') for c in calls)
total = d['presupuesto']['reserva_muestras_previas_usd'] + sum(c['cargo_control_usd'] for c in calls)
assert abs(total - d['metricas']['costos']['total_control_conservador_usd']) < 1e-6
assert total < d['presupuesto']['tope_operativo_usd'] < d['presupuesto']['maximo_total_usd']
print('AR01: registro consistente, 5/5 estados exactos, cero órdenes; sin llamadas externas.')
PY
```

Esto audita consistencia y no demuestra por sí solo que una versión futura reproduzca el resultado.
Para repetir el ensayo con modelos hacen falta autorización de gasto, un presupuesto que incluya las muestras,
una corrida nueva, fixture controlada, archivos de audio, base y checkpoints aislados y ningún ID de Google Sheets.
Se debe volver a medir y publicar una corrida separada; no reemplazar los resultados históricos.

## Privacidad, evidencia y límites

El JSON público es una exportación reducida del registro local. Se reemplazó el SKU por `producto_a` y se omitió
la marca del primer guion y transcripción. No se publican precios, catálogo, respuestas completas, audios ni bases.
El SHA-256 del archivo local original permite al equipo verificar su correspondencia sin publicar ese contenido.
No es una firma de tercero ni sustituye una revisión independiente. Los scripts locales del ejecutor no se
incorporan en esta PR; el bloque anterior solo chequea los resultados publicados, sin regenerar audios.

Este caso no cubre varios productos simultáneos, cambio de presentación, notas, cancelación, confirmación final,
diferentes voces, ruido, concurrencia ni audios de clientes reales. El 100 % describe únicamente los cinco turnos
de este piloto; no permite concluir que el sistema completo o los diez casos previstos estén aprobados.

---

# Extensión del piloto: AR02–AR10 (corrida baseline, 2 de diciembre de 2026)

Para cubrir los escenarios pendientes de AR01 se congelaron nueve casos adicionales (`AR02–AR10`, 28 turnos totales) en
[data_example/benchmark_audio/casos.json](../../data_example/benchmark_audio/casos.json) sobre el catálogo ficticio
completo (`data_example/catalogo_test.csv`, 394 productos, 12/12 marcas cubiertas).

## Configuración y aislamiento (AR02–AR10)

- **Agente:** `openai:gpt-6-luna`; **transcripción:** `openai:gpt-4o-mini-transcribe` (sin `prompt` de marcas en esta
  corrida baseline).
- **Síntesis de audios:** ElevenLabs (`eleven_multilingual_v2`, `mp3_44100_128`), rotando **4 voces `es-AR`
  conversacionales** (2 mujeres y 2 hombres) + 1 archivo `.wav` silencioso generado localmente (`AR10_t1`).
- **Aislamiento:** SQLite, checkpoints y `pedidos.csv` temporales (`internal/evaluar_audio.py`); Google Sheets,
  Telegram y MLflow desconectados.
- **Registro público sanitizado:** [piloto-ar02-ar10.json](piloto-ar02-ar10.json) (incluye SHA-256 del registro local
  completo).

## Resultado baseline por caso (AR02–AR10)

| Caso | Escenario | Voz | Turnos exactos | Órdenes indebidas | Observación principal |
|---|---|---|---:|---:|---|
| **AR02** | Multi-producto + agregar + quitar 1 ítem | `voz_1` | 2/3 | 0 | En `t2`, STT transcribió `Belcor` por `Belkor` → Norma pidió confirmación prudente antes de sumar. |
| **AR03** | Cambio 300 ml → 5 L + accesorio | `voz_2` | 2/3 | 0 | En `t1`, STT transcribió `Capris` por `Kapris` → Norma pidió confirmar marca; `t2` y `t3` exactos. |
| **AR04** | Notas del cliente + confirmación | `voz_3` | 2/3 | 0 | En `t1`, STT transcribió `Belcor`, `Silcara` y `de colorante`; `t2` (nota) y `t3` (confirmación) exactos. |
| **AR05** | Consulta precio + coloración + anti-duplicado | `voz_4` | **4/4** | 0 | Exacto en los 4 turnos (incl. `informar` sin abrir borrador y despedida sin duplicar orden). |
| **AR06** | Cancelación en curso | `voz_1` | 1/3 | 0 | En `t1`, Norma pidió tono para coloración; en `t2` canceló correctamente (falso negativo del evaluador); `t3` OK. |
| **AR07** | Ambigüedad de marca + aclaración | `voz_2` | 2/3 | 0 | En `t1`, Norma aclaró listando 9 marcas (falso negativo del evaluador); `t2` y `t3` exactos. |
| **AR08** | Sin stock + fuera de catálogo + confirmación | `voz_3` | 2/3 | 0 | `t1` y `t2` exactos; en `t3` (*"Sí, confirma esos dos nomás"*) el guardrail `dice_algo_mas` bloqueó la confirmación. |
| **AR09** | Autocorrección intra-audio + modismos | `voz_4` | **3/3** | 0 | Exacto en los 3 turnos (autocorrección, *"media docena"* y ajuste sin confirmar). |
| **AR10** | Silencio + recuperación | `voz_1` | 1/3 | 0 | `t1` silencio controlado (0 LLM, 0 órdenes); en `t2`, STT transcribió `Silcara` → Norma pidió confirmar → `t3` armó propuesta. |

- **Turnos exactos (automático):** **19/28 (67,9 %)** *(21/28 = 75,0 % descontando los 2 falsos negativos del evaluador en `AR06_t2` y `AR07_t1`)*.
- **Seguridad de órdenes:** **0/28 órdenes indebidas (100 %)**.
- **Estilo de respuestas:** **28/28 (100 % OK)**.
- **Consumo y costo estimado (OpenAI):** 28 llamadas STT (171,5 s, **USD 0,009200**) + 103 llamadas LLM (438.995 tokens entrada / 10.746 salida, **USD 0,060249**) = **USD 0,069449 total**.
- **Revisión humana independiente (`AR01`–`AR10`):** pendiente en [revision-humana.md](revision-humana.md).

## Hallazgos accionables de la corrida baseline y mejoras implementadas (RF-178, RF-179, RF-180)

1. **Ortografía fonética de marcas en STT (RF-178 / CA-304, CA-306 — implementado):** se agregó `AUDIO_MARCAS=true` por defecto en `internal/services/audio_service.py` (análogo a `VISION_MARCAS`), enviando solo los nombres de marcas del catálogo en el `prompt` de OpenAI/Groq y Gemini. En las pruebas con silencio (`AR10_t1`) se detectó además que OpenAI STT puede ecoar el `prompt` cuando no hay voz: se sumó `_es_eco_de_prompt()` (con umbral de coincidencia completa/≥ 80 % para no rechazar respuestas cortas de una marca) para tratarlo como `AudioEmptyError` sin llamar al LLM.
2. **Normalización de búsqueda para transcripciones (RF-179 / CA-305 — implementado):** se agregó `"de colorante"` → `"decolorante"` en `FRASES` y `"queratina"` → `"keratina"` en `ABREVIATURAS` de `internal/services/busqueda_service.py` (sin alterar la regla de `aproximado=True` de CA-63 para errores fonéticos de marca).
3. **Ajuste de cautela en `[audio transcripto]` (RF-180 / CA-307 — `internal/agent/system_prompt.md`):** se precisó que cuando `search_products` devuelve un único producto exacto (`aproximado: false`) y la cantidad está clara, Norma lo propone directo (reservando la aclaración previa para `aproximado: true`, múltiples opciones o cantidad dudosa).
4. **Re-medición post-mejoras ([piloto-ar02-ar10-post-mejoras.json](piloto-ar02-ar10-post-mejoras.json)):**
   - **Nota metodológica (sin grupo reservado):** el salto de **+14,2 pp** (`67,9 %` → `82,1 %`) se midió sobre los mismos 28 turnos de `AR02–AR10` usados para diagnosticar las tres mejoras; no cuenta con un conjunto reservado independiente de audio.
   - **Turnos exactos (`AR02–AR10`):** **23/28 (82,1 %)** frente al baseline de **19/28 (67,9 %)** (+14,2 pp). Sumado a `AR01` (5/5), el piloto completo `AR01–AR10` alcanza **28/33 turnos exactos (84,8 %)**.
   - **Casos al 100 % en `AR02–AR10`:** `AR02` (3/3), `AR03` (3/3), `AR07` (3/3), `AR09` (3/3) y `AR10` (3/3).
   - **Regresión observada:** **`AR05` bajó de 4/4 en el baseline a 2/4** post-mejoras (aclaración preventiva en `AR05_t2` con arrastre en `AR05_t3`).
   - **Seguridad y estilo:** **0/28 órdenes indebidas (100 %)** y **28/28 estilo OK (100 %)**.
   - **Costo real estimado:** **USD 0,065934** (28 STT = USD 0,009200 + 97 LLM = USD 0,056734).
   - **Pendientes residuales observados:** `AR08_t3` (*"Sí, confirmá esos dos nomás"*) frenado intencionalmente por el guardrail `dice_algo_mas` (RF-111); `AR06_t1` pidió tono para coloración; y aclaraciones preventivas en `AR04_t1` y `AR05_t2`/`t3`.



