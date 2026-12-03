# Guion de la presentación v6

Para [`presentacion-opcion-3-v6.html`](presentacion-opcion-3-v6.html). Son **10 minutos** con los tres integrantes,
y el foco está en las cuatro preguntas de la consigna: cuál es el problema, por qué importa, qué hace la solución y
qué datos usa. Las diapositivas no dicen quién presenta cada una: el reparto está solo en este guion.

| Bloque | Diapositivas | Quién | Tiempo |
|---|---|---|---|
| Problema, cómo funciona, por qué importa y qué hace Norma | 1 a 5 | Fernando | 3:30 |
| Datos y benchmark de fotos | 6 y 7 | Federico | 3:30 |
| Resultados, limitaciones y cierre | 8 y 9 | Pablo | 3:00 |

Las preguntas van al final, en la diapositiva 10, «¿Preguntas?», que queda en pantalla mientras tanto. Tiene el QR al bot, el
QR al repositorio y 10 productos del catálogo de prueba para pedirle algo al bot. Para que funcione, el bot de la demo
tiene que estar corriendo, abierto a cualquiera (`TELEGRAM_ALLOWED_USER_IDS=*`) y con el catálogo de prueba
(`data_example/catalogo_test.csv`, el valor por defecto en desarrollo). Con el catálogo real no encuentra esos
productos. No hay apéndice: las diapositivas técnicas de la v5 se sacaron, y la tabla de abajo dice en qué documento
está cada respuesta.

Todos los números salen de los documentos del repo: `docs/benchmark-manuscritos/`, `docs/benchmark-agente/` y
`docs/benchmark-audio/`. El del audio es preliminar: usa voces sintéticas y todavía falta un benchmark con personas
reales equivalente al de fotos.

---

## Fernando · 3:30

### 1. Portada · 0:15

> Somos el grupo 10. Les vamos a mostrar Norma, un agente que toma los pedidos de una distribuidora de perfumería
> tal como llegan, ya sea una foto de una lista escrita a mano, un audio o un mensaje, y los convierte en órdenes de compra.

### 2. El problema · 1:00

> Hoy los clientes piden por chat, y piden como les sale: una foto de una lista en un cuaderno, un audio o un
> mensaje con abreviaturas como "2 mascara argan x 1k". Del otro lado hay una persona que recibe todo eso y lo pasa a
> mano, renglón por renglón, contra una planilla de 1.090 códigos. Cuando algo no se entiende, le escribe al cliente,
> y esa ida y vuelta sigue hasta que el pedido queda acordado y pasa a preparación.

### 3. Cómo funciona · 0:30

> Antes de entrar en detalle, el recorrido completo. El cliente manda el pedido por Telegram, en texto, audio o
> foto. El audio se transcribe y la foto se lee a JSON. El agente busca en el catálogo y arma una propuesta, y el
> cliente la confirma o la corrige; si corrige, vuelve al agente. El pedido se registra solo cuando el cliente
> confirma, y el equipo lo ve en el dashboard.

### 4. Por qué importa · 0:45

> El cuello de botella es esa persona transcribiendo: lleva tiempo, y un error de producto, medida o cantidad llega
> directo a preparación. Además, el cliente espera la confirmación. Pasarlo a un portal B2B no funciona, porque el
> cliente ya eligió el chat. La solución tiene que aceptar el pedido como llega.

### 5. Qué hace Norma · 1:00

> Seguimos una foto de punta a punta. Primero, un modelo de visión lee la hoja y la pasa a JSON: producto, marca,
> presentación y cantidad. Solo lee, no busca nada. Después, una búsqueda tolerante, que no usa LLM, hace el match
> con el catálogo y marca cada renglón: este es único, este tiene varias opciones.
>
> Con eso, Norma confirma lo seguro y pregunta lo dudoso: "ya te armé las máscaras y los shampoo, del oxidante me
> falta saber si es de 90 o de 900".

**Pase:** "Para que esto funcione, la pieza clave es leer bien la foto. Federico cuenta cómo elegimos el modelo."

---

## Federico · 3:30

### 6. Pocos datos reales: armamos los nuestros · 1:45

> El negocio nos dio el catálogo real, pero solo 3 fotos y 1 audio de pedidos reales, y con eso no se puede medir
> qué modelo lee mejor. Así que armamos nuestro propio benchmark. Sorteamos listas de 15 renglones del catálogo de
> prueba, con trampas a propósito: abreviaturas, un "1" que parece "7", marcas parecidas, "media docena".
>
> Con un Google Form, 16 personas copiaron su lista a mano y subieron la foto. Juntamos 16 pedidos, como este, y como
> sabemos qué decía cada lista, sabemos la respuesta correcta. Las separamos por persona: 8 hojas para elegir el
> modelo y 8 reservadas, que medimos una sola vez al final.
>
> El puntaje es por renglón y va de 0 a 1. Si el modelo leyó bien el producto y la cantidad, vale 1. Si lo leyó
> pero marcó una duda, vale 0,8, porque el agente le va a preguntar al cliente y no se equivoca. Si erró el tono o la
> cantidad, vale menos, y si se salteó el renglón, 0. El puntaje de la hoja, S, suma todo y lo divide por los
> renglones pedidos, y lo que el modelo inventó de más también resta.
>
> Aparte contamos los errores graves: lo que llega mal a preparación sin que nadie avise, como un renglón que falta,
> uno que sobra o una cantidad muy distinta. Para elegir un modelo, sus errores graves no pueden pasar del 2 % de los
> renglones: en las 116 de las hojas reservadas, como mucho 2.

### 7. Por qué Terra y no Luna · 1:45

> Probamos cinco modelos con el mismo prompt: dos de API y tres locales. En desarrollo, Terra saca 0,96 y Luna 0,80.
> Los locales no pasan de 0,56, y además a veces devuelven un JSON inválido y pierden la hoja entera.
>
> La diferencia aparece con la letra difícil. En esta hoja, Luna saca 0,51 y Terra 0,87. En las 8 hojas reservadas,
> Terra mantiene 0,95 con 2,6 % de errores graves, contra 0,86 y 8,6 % de Luna.
>
> Terra cuesta unas 7 veces más por foto, un centavo y medio de dólar. Por eso lo usamos solo para las fotos, y Luna
> queda para el texto.

**Pase:** "Eso es la lectura de la foto. Pablo muestra cómo anda el agente completo y cuánto cuesta."

---

## Pablo · 3:00

### 8. El agente completo, medido · 1:45

> Medimos el agente con 112 conversaciones de prueba: 24 pedidos largos como los reales, 50 mensajes cortos y 38 con
> trampas, como un «sí» con condiciones o un producto que no vendemos. Una conversación cuenta como acierto si termina
> como esperábamos: el pedido con los productos y las cantidades exactas, o la pregunta o el rechazo que corresponde.
> Comparamos a Norma con dos alternativas simples. La primera no usa LLM: separa el mensaje por renglón, saca la
> cantidad con reglas y se queda con el primer resultado de la búsqueda. Acierta el 11,6 % de las conversaciones. La segunda es el mismo LLM que usa Norma, pero solo: le pasamos el
> catálogo en el prompt y le pedimos el pedido, sin tools ni controles. Llega al 43,8 %. Norma, con ese mismo LLM más
> la búsqueda, las skills y los controles en código, llega al 93,2 %. La diferencia no es el modelo: es lo que
> armamos alrededor.
>
> Lo más importante es que Norma registró cero pedidos sin confirmación del cliente, contra 7 y 6 de las otras dos.
> Ese control está en el código, no en el prompt. Con audios, el piloto da 84,8 % de exactitud en 10 conversaciones
> (28 de 33 audios sintéticos), pero todavía es preliminar. Operarlo con 60 pedidos por día cuesta unos 39 dólares por
> mes, contando el servidor.

### 9. Limitaciones y cierre · 1:15

> Lo que todavía no resolvimos: de las 16 hojas, usamos 8 para elegir el modelo y guardamos 8 para medirlo una sola
> vez, sin tocar nada. En esas 8, Terra se equivocó sin avisar en 3 de los 116 renglones: leyó mal una cantidad,
> separó una marca y la búsqueda no la encontró, y leyó bien un renglón que la persona había copiado distinto de la
> lista. El tope que nos habíamos puesto era 2 de 116, así que quedamos un renglón arriba: hacen falta más hojas.
> Además, nos falta un benchmark con pedidos reales de la distribuidora y cargar su catálogo real: la búsqueda de lo
> que se lee en la foto la ajustamos con el catálogo de prueba, y un pedido real va a traer productos y formas de
> escribirlos que no probamos. Al audio le falta un benchmark con voces de personas reales, como hicimos con las
> fotos, y por ahora solo usamos Telegram.
>
> *(Si sobra tiempo, clic en "qué aprendimos".)* Nos llevamos dos cosas: un benchmark propio dice más que un ranking
> general, y lo que el negocio no puede arriesgar se valida en código, no en el prompt.
>
> En resumen: el LLM lee, el catálogo valida y el cliente confirma.

### 10. ¿Preguntas? · fuera de los 10 minutos

> Les dejamos dos QR: uno abre el bot en Telegram y el otro, el repositorio. Mientras preguntan, pueden mandarle un
> pedido con alguno de estos productos, por mensaje, audio o foto. ¿Preguntas?

---

## Preguntas probables y dónde está la respuesta

| Pregunta | Quién responde | Dónde |
|---|---|---|
| ¿Cómo está armado el agente? | Fernando | Diapositiva 3 (cómo funciona), `internal/skills/` y `internal/agent/tool_registry.py` |
| ¿Por qué no usaron embeddings? | Fernando | `docs/spec/busqueda-tolerante.md` (recall@3 de 0,943, sin LLM) |
| ¿Cómo se calcula S? ¿Por qué 2 %? | Federico | `docs/spec/benchmark-manuscritos.md` |
| ¿Por qué no un modelo local? | Federico | Diapositiva 7: S entre 0,46 y 0,56, y JSON inválido |
| ¿De dónde sale el costo? | Pablo | Diapositiva 8 y `docs/benchmark-agente/README.md` |
| ¿Qué pasa si el modelo inventa un producto? | Pablo | `MEJORAS.md` y `internal/agent/tool_registry.py` (solo entran los SKU que devuelven las tools) |
