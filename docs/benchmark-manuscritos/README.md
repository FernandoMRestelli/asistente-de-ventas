# Validación de la lectura de pedidos escritos a mano

Resumen de las pruebas del 2026-11-26 al 2026-12-01: qué modelo de visión conviene para leer la foto de un pedido
escrito a mano y pasarlo a JSON. El diseño completo y la discusión de cada prueba están en
[`benchmark-pedidos-manuscritos.md`](../benchmark-pedidos-manuscritos.md) (§10 a §12); la scoring y los requisitos, en
la [spec](../spec/benchmark-manuscritos.md).

**Resultado:** `gpt-6.1-terra` es el mejor en las 8 hojas de desarrollo, con S = 0,96 y 1,7 % de errores graves, y es
el único que pasa el filtro de elegibilidad. Cuesta 1,5 centavos de dólar por foto. Los modelos locales, incluido uno
de 9 B cuantizado, se quedan entre 0,46 y 0,56.

**En el reservado** (8 hojas que nadie miró, medidas una sola vez el 2026-12-01), Terra saca **S = 0,95** con
**2,6 % de errores graves** (3 en 116 renglones) y Luna 0,86 con 8,6 %. Terra vuelve a ganar con casi el mismo S que
en desarrollo, pero queda **apenas arriba del filtro del 2 %**: no es elegible por un renglón. Uno de los tres errores
es un renglón que la persona cambió al copiar y que Terra leyó tal cual (ver [abajo](#resultado-en-el-reservado)).

## Cómo se midió

1. **Las fotos.** 14 personas copiaron a mano una lista ficticia de 15 renglones y subieron la foto con un Google
   Form (16 fotos). Cada lista sale de un pool de productos del catálogo de prueba (`data_example/catalogo_test.csv`), sorteado, con trampas a
   propósito: abreviaturas, números que se confunden («1» y «7»), marcas parecidas, medidas y cantidades en palabras.
2. **Desarrollo y reservado.** Las personas se reparten 40/60: con las 8 fotos de `desarrollo` (6 personas) se
   elige el modelo; las 8 del `reservado` quedan sin mirar, para medir una sola vez al final.
3. **Revisión.** Cada foto se compara con su lista. En `p02-A` la persona no copió tres renglones y escribió otro sin
   la cantidad: esos cuatro no se le cuentan a ningún modelo.
4. **El puntaje.** Por renglón: producto y cantidad bien vale 1; un renglón con duda vale menos, porque el agente lo
   pregunta; un error que sale sin aviso (cantidad lejos, producto de más, renglón omitido) es un **error grave**.
   S es la suma sobre los renglones esperados. Hay dos niveles: **(a) lectura** (¿transcribió bien?) y
   **(b) lectura + búsqueda** (¿el SKU y la cantidad que salen del catálogo son los pedidos?). El (b) es el que importa.
   Una configuración es **elegible** solo si sus errores graves no pasan del 2 %.
5. **Mismo prompt para todos**, con la lista de marcas del catálogo (`VISION_MARCAS`). Los modelos de API devuelven el
   JSON con el esquema forzado; los locales lo escriben como texto.

## Resultado por modelo (8 hojas de desarrollo, 116 renglones)

| Modelo | Dónde corre | S (a) lectura | S (b) lectura + búsqueda | Intervalo de (b) | Errores graves (b) | Elegible | JSON válido | Segundos por hoja | USD por foto |
|---|---|---|---|---|---|---|---|---|---|
| `gpt-6.1-terra` | API de OpenAI | 0,92 | **0,96** | [0,93; 0,98] | **1,7 %** | **sí** | 8 de 8 | ≈ 29 | 0,0146 |
| `gpt-6-luna` | API de OpenAI | 0,70 | 0,80 | [0,67; 0,92] | 15,5 % | no | 8 de 8 | ≈ 23 | 0,0022 |
| Qwen3-VL 2B | Local, bf16 (transformers) | 0,35 | 0,56 | [0,42; 0,69] | 31,0 % | no | 8 de 8 | ≈ 96 | 0 |
| Qwen3.5 4B | Local, bf16 (transformers) | 0,31 | 0,48 | [0,25; 0,68] | 47,4 % | no | 6 de 8 | ≈ 163 | 0 |
| Qwen3.5 9B | Local, 4 bits (MLX) | 0,39 | 0,46 | [0,25; 0,67] | 48,3 % | no | 6 de 8 | ≈ 97 | 0 |

Los locales corrieron en una Mac M5 con 16 GB. Las 8 hojas con los dos modelos de API costaron unos USD 0,13.

## Hoja por hoja

S del nivel (b) de cada modelo. «inv» es un JSON que no cumple el esquema, y vale 0. En cada hoja, el registro tiene
la tabla de renglones (lo esperado al lado de lo que leyó cada modelo) y el JSON completo que devolvió cada uno.

| Foto | Terra | Luna | Qwen3-VL 2B | Qwen3.5 4B | Qwen3.5 9B (4 bits) | Detalle |
|---|---|---|---|---|---|---|
| <img src="../../tests/fixtures/benchmark_manuscritos/fotos/p01-A.jpg" alt="Foto p01-A" width="140"> | 0,99 | 0,97 | 0,81 | inv | 0,92 | [p01-A](2026-11-30-desarrollo-8.md#p01-a) |
| <img src="../../tests/fixtures/benchmark_manuscritos/fotos/p02-A.jpg" alt="Foto p02-A" width="140"> | 0,95 | 0,84 | 0,63 | 0,48 | 0,56 | [p02-A](2026-11-30-desarrollo-8.md#p02-a) |
| <img src="../../tests/fixtures/benchmark_manuscritos/fotos/p02-B.jpg" alt="Foto p02-B" width="140"> | 0,97 | 0,87 | 0,49 | 0,64 | inv | [p02-B](2026-11-30-desarrollo-8.md#p02-b) |
| <img src="../../tests/fixtures/benchmark_manuscritos/fotos/p06-A.jpg" alt="Foto p06-A" width="140"> | 0,87 | 0,51 | 0,26 | 0,44 | 0,40 | [p06-A](2026-11-30-desarrollo-8.md#p06-a) |
| <img src="../../tests/fixtures/benchmark_manuscritos/fotos/p07-A.jpg" alt="Foto p07-A" width="140"> | 0,97 | 0,55 | 0,34 | inv | 0,54 | [p07-A](2026-11-30-desarrollo-8.md#p07-a) |
| <img src="../../tests/fixtures/benchmark_manuscritos/fotos/p07-B.jpg" alt="Foto p07-B" width="140"> | 0,96 | 0,81 | 0,54 | 0,59 | 0,53 | [p07-B](2026-11-30-desarrollo-8.md#p07-b) |
| <img src="../../tests/fixtures/benchmark_manuscritos/fotos/p08-A.jpg" alt="Foto p08-A" width="140"> | 0,97 | 0,97 | 0,82 | 0,92 | inv | [p08-A](2026-11-30-desarrollo-8.md#p08-a) |
| <img src="../../tests/fixtures/benchmark_manuscritos/fotos/p14-A.jpg" alt="Foto p14-A" width="140"> | 0,97 | 0,95 | 0,63 | 0,71 | 0,73 | [p14-A](2026-11-30-desarrollo-8.md#p14-a) |

## Resultado en el reservado

Las 8 hojas de `reservado` (8 personas, 116 renglones esperados), corridas una sola vez el 2026-12-01 con el mismo
prompt que desarrollo (huella `268e151f`, con `VISION_MARCAS`). El reservado quedó congelado antes de correrlo: las
personas nuevas van a desarrollo. Registro completo en [2026-12-01-reservado](2026-12-01-reservado.md); las fotos no
se versionan.

| Modelo | S (a) lectura | S (b) lectura + búsqueda | Intervalo de (b) | Errores graves (b) | Elegible | JSON válido | Segundos por hoja | USD por foto |
|---|---|---|---|---|---|---|---|---|
| `gpt-6.1-terra` | 0,93 | **0,95** | [0,93; 0,97] | **2,6 %** (3) | no, por un renglón | 8 de 8 | ≈ 24 | 0,0146 |
| `gpt-6-luna` | 0,79 | 0,86 | [0,79; 0,93] | 8,6 % (10) | no | 8 de 8 | ≈ 20 | 0,0021 |

| Foto | Terra | Luna |
|---|---|---|
| p03-A | 0,97 | 0,89 |
| p04-A | 0,91 | 0,93 |
| p05-A | 0,96 | 0,96 |
| p09-A | 0,97 | 0,93 |
| p10-A | 0,88 | 0,82 |
| p11-A | 0,93 | 0,93 |
| p12-A | 0,97 | 0,64 |
| p13-A | 0,99 | 0,82 |

- **Los tres errores graves de Terra:** en `p04-A` leyó bien «una docena spray brillo Silkara» pero escribió la marca
  separada («Silk ara»), y al armar el renglón quedó solo «spray brillo»: el error es de la búsqueda, no de la lectura.
  En `p11-A` leyó la cantidad «(4)» en vez de «(1)» sin marcar duda. En `p10-A` leyó un renglón que la persona escribió
  distinto de la lista (abajo).
- **`p10-A` se revisó a mano** porque Terra y Luna leían 12 de 15 renglones (§3.6 de la spec): la hoja tiene 12. La
  persona no copió tres renglones y escribió otro con la medida y la cantidad de uno de los salteados. Como en `p02-A`,
  esos cuatro no se le cuentan a ningún modelo (`sin_copiar`). El renglón cambiado sí está en la hoja, Terra lo leyó
  bien y, como no está en la lista, cuenta como renglón de más: es uno de los tres errores graves. **No se cambió
  ninguna regla mirando el reservado**: el número oficial es 2,6 %. Sin ese renglón serían 2 en 116 (1,7 %), como en
  desarrollo.
- **Luna mejora en el reservado** (0,80 → 0,86), pero con 10 errores graves sigue muy lejos del filtro.
- **Con la búsqueda de `develop`** (sin #138), Terra da 0,94 y 3,4 %: el arreglo del tono «5.0» recupera un renglón de
  `p09-A`. Los números de esta sección son con #138.

## Lo que mostró desarrollo

Sobre las 8 hojas de desarrollo y los cinco modelos (las dos primeras tablas). El reservado, con solo los dos modelos
de API, está en la sección anterior.

- **Terra gana en las 8 hojas, y la ventaja crece con la letra difícil.** Con letra clara Luna está cerca (0,97 en
  `p01-A` y `p08-A`); con letra difícil se separan: `p06-A` 0,51 → 0,87 y `p07-A` 0,55 → 0,97.
- **Los errores graves de Terra son dos en 116 renglones:** un renglón omitido y una cantidad mal leída sin duda,
  los dos en `p06-A`. Luna tiene 18: 13 renglones omitidos, 2 cantidades mal leídas sin duda y 3 renglones de más que
  saldrían en el pedido.
- **Los modelos locales no alcanzan.** El mejor, Qwen3-VL 2B, llega a 0,56. Los Qwen3.5 leen un poco mejor cuando
  el JSON sale bien (0,64 el 4B y 0,61 el 9B, contando solo esas hojas), pero en 2 de cada 8 hojas escriben un valor
  fuera del esquema («docena» como unidad, un `null` donde va texto) y pierden la hoja entera. A los modelos de API no
  les pasa porque el esquema se les fuerza.
- **Cuantizar sirve para entrar en memoria, no para leer mejor.** Qwen3.5 9B en 4 bits ocupa 6 GB (19 GB en bf16) y
  corre más rápido que el 4B sin cuantizar (97 s contra 163 s por hoja), pero no lee mejor.
- **`VISION_MARCAS` ayuda** (§10.1 del diseño): sumar la lista de marcas al prompt subió a Luna de 0,56 a 0,73 en la
  primera prueba, con unos 90 tokens más por foto. Todas las corridas de esta tabla lo usan.
- **Una diferencia de 0,02 o 0,03 entre corridas es ruido:** con la misma foto y el mismo prompt, Luna dio 0,73 y 0,70
  en dos corridas. Qwen local dio exactamente lo mismo.

## Prueba con un pedido real

Además del benchmark, Terra leyó la foto de un pedido real de un cliente a la distribuidora, con el encabezado
recortado para no mandar el nombre. La foto y lo que leyó quedan fuera del repo, en `data/pruebas/`, porque son datos
de un cliente. Es una sola hoja, así que muestra un ejemplo y no es una medición:

- **27 renglones** en bloques por marca, con 9 tonos de coloración en dos columnas, comillas de repetición y números
  anotados en el margen que no son parte del pedido.
- **Ninguna cantidad ni tono mal, ningún renglón omitido ni de más**, y no tomó los números del margen como cantidades.
- **20 renglones bien, 2 con duda y 5 con la marca mal leída sin duda** (marcas escritas con letra poco legible).
- **La búsqueda del bot no sacó ningún producto equivocado como seguro:** rescató dos de las marcas mal leídas y dejó
  el resto para que el agente pregunte. Pero son unas 20 preguntas en un pedido de 27 renglones: el cuello de botella
  pasa de la lectura a cómo se arma el renglón antes de buscarlo (por ejemplo, el título de un bloque queda como
  nombre del producto).

En otra foto real más corta (3 renglones, en `tests/fixtures/imagenes_pedidos/`), Terra leyó un «1» con rayita como
«2» sin dudar: es el mismo tipo de error que le quedó en el benchmark.

## Qué falta

El estado y los pasos en orden están en la [§10 de la spec](../spec/benchmark-manuscritos.md#10-dónde-estamos-y-próximos-pasos).
En corto:

1. ~~Validar la scoring con el orden a mano~~: se salteó, porque el equipo no tiene a alguien con criterio de negocio
   para ordenar los pares (§8 de la spec). Las medidas que no dependen de la scoring (F1, errores graves) dan el mismo
   ganador.
2. ~~Ajustar la búsqueda del tono `5.0`~~: #138.
3. ~~Medir el reservado~~: hecho el 2026-12-01 (arriba). Queda que el equipo decida si Terra, con 2,6 % de errores
   graves en el reservado, se usa igual en el bot.
4. Probar el bot de punta a punta con 3 a 5 fotos nuevas. Desde #133 el bot busca en el mismo catálogo
   (`catalogo_test.csv`) y lee con el mismo prompt que el benchmark. El resumen por foto, sin datos de las personas,
   queda en este directorio: las trazas de MLflow son locales.
5. Juntar más fotos: con 8 hojas los intervalos de Terra y Luna ya no se pisan, pero el filtro del 2 % se decide por
   uno o dos renglones.
6. Si se quiere un modelo local, forzar el JSON Schema al generar para que no pierda hojas enteras.

## Registros de cada corrida

Cada registro tiene, por modelo, el puntaje y lo que gastó, y por foto la imagen, cada renglón esperado al lado de lo
que leyó cada modelo y el JSON completo que devolvió (RF-161). Se generan con

```bash
python -m internal.evaluar_manuscritos puntuar <corrida> --precio <proveedor:modelo>=ENTRADA,SALIDA \
  --registro docs/benchmark-manuscritos/<corrida>.md
```

y muestran la foto de cada hoja si está en `tests/fixtures/benchmark_manuscritos/fotos/<id>.jpg` (el hook de archivos
prohibidos solo deja versionar imágenes dentro de `tests/`). Las fotos de esa carpeta son las 8 de desarrollo,
achicadas a 1200 px y sin metadatos; las originales y las del reservado no se versionan.

| Corrida | Fotos | Modelos |
|---|---|---|
| [2026-11-30-tres-modelos](2026-11-30-tres-modelos.md) | 3 de desarrollo | Qwen3-VL 2B, `gpt-6-luna`, `gpt-6.1-terra` |
| [2026-11-30-desarrollo-8](2026-11-30-desarrollo-8.md) | 8 de desarrollo | Qwen3-VL 2B, Qwen3.5 4B, Qwen3.5 9B en 4 bits (MLX), `gpt-6-luna`, `gpt-6.1-terra` |
| [2026-12-01-reservado](2026-12-01-reservado.md) | 8 del reservado, una sola vez (sin fotos) | `gpt-6-luna`, `gpt-6.1-terra` |
