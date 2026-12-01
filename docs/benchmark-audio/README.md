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
