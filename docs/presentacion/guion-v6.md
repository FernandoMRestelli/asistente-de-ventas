# Guion de la presentación v6

Para [`presentacion-opcion-3-v6.html`](presentacion-opcion-3-v6.html). Son **10 minutos** con los tres integrantes,
y el foco está en las cuatro preguntas de la consigna: cuál es el problema, por qué importa, qué hace la solución y
qué datos usa. El pie de cada diapositiva dice quién la presenta.

| Bloque | Diapositivas | Quién | Tiempo |
|---|---|---|---|
| Problema, por qué importa y qué hace Norma | 1 a 4 | Fernando | 3:30 |
| Datos y benchmark de fotos | 5 y 6 | Federico | 3:30 |
| Resultados, limitaciones y cierre | 7 y 8 | Pablo | 3:00 |

Después del cierre, la diapositiva 9, «Probá Norma», queda en pantalla durante las preguntas. Tiene el QR al bot, el
QR al repositorio y 10 productos del catálogo de prueba para pedirle algo al bot. Para que funcione, el bot de la demo
tiene que estar corriendo, abierto a cualquiera (`TELEGRAM_ALLOWED_USER_IDS=*`) y con el catálogo de prueba
(`data_example/catalogo_test.csv`, el valor por defecto en desarrollo). Con el catálogo real no encuentra esos
productos. El resto del apéndice (diapositivas 10 a 15) no se presenta: queda para las preguntas.

Todos los números salen de los documentos que cita el pie de cada diapositiva. El del audio es preliminar: todavía no
tiene revisión humana independiente.

---

## Fernando · 3:30

### 1. Portada · 0:15

> Somos el grupo 10. Les vamos a mostrar Norma, un agente que toma los pedidos de una distribuidora de perfumería
> tal como llegan, ya sea una foto de una lista escrita a mano, un audio o un mensaje, y los convierte en órdenes.

### 2. El problema · 1:00

> Hoy los clientes piden por chat, y piden como les sale: una foto de una lista en un cuaderno, un audio o un
> mensaje con abreviaturas como "2 mascara argan x 1k". Del otro lado hay una persona que recibe todo eso y lo pasa a
> mano, renglón por renglón, contra una planilla de 1.090 códigos. Cuando algo no se entiende, le escribe al cliente,
> y esa ida y vuelta sigue hasta que el pedido queda acordado y pasa a preparación.

### 3. Por qué importa · 0:45

> El cuello de botella es esa persona transcribiendo: lleva tiempo, y un error de producto, medida o cantidad llega
> directo a preparación. Además, el cliente espera la confirmación. Pasarlo a un portal B2B no funciona, porque el
> cliente ya eligió el chat. La solución tiene que aceptar el pedido como llega.

### 4. Qué hace Norma · 1:30

> Seguimos una foto de punta a punta. Primero, un modelo de visión lee la hoja y la pasa a JSON: producto, marca,
> presentación y cantidad. Solo lee, no busca nada. Después, una búsqueda tolerante, que no usa LLM, hace el match
> con el catálogo y marca cada renglón: este es único, este tiene varias opciones.
>
> Con eso, Norma confirma lo seguro y pregunta lo dudoso: "ya te armé las máscaras y los shampoo, del oxidante me
> falta saber si es de 90 o de 900". El pedido se registra solo cuando el cliente confirma, y el equipo lo ve en el
> dashboard. Los audios se transcriben y los textos entran directo, y siguen el mismo camino.

**Pase:** "Para que esto funcione, la pieza clave es leer bien la foto. Federico cuenta cómo elegimos el modelo."

---

## Federico · 3:30

### 5. Pocos datos reales: armamos los nuestros · 1:45

> El negocio nos dio el catálogo real, pero solo 3 fotos y 1 audio de pedidos reales, y con eso no se puede medir
> qué modelo lee mejor. Así que armamos nuestro propio benchmark. Sorteamos listas de 15 renglones del catálogo de
> prueba, con trampas a propósito: abreviaturas, un "1" que parece "7", marcas parecidas, "media docena".
>
> Con un Google Form, 16 personas copiaron su lista a mano y subieron la foto. Juntamos 16 pedidos, como este, y como
> sabemos qué decía cada lista, sabemos la respuesta correcta. Las separamos por persona: 8 hojas para elegir el
> modelo y 8 reservadas, que medimos una sola vez al final.
>
> El puntaje es por renglón. Un renglón que sale mal sin aviso es un error grave, porque llega así al pedido, y un
> modelo sirve solo si tiene hasta 2 % de errores graves.

### 6. Por qué Terra y no Luna · 1:45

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

### 7. El agente completo, medido · 1:45

> Medimos el agente con 112 conversaciones guionadas, cada una tres veces, contra dos alternativas simples. Un
> script sin LLM acierta 11,6 % de los pedidos, y el mismo modelo sin tools ni controles, 43,8 %. Norma llega a
> 93,2 %.
>
> Lo más importante es que Norma registró cero pedidos sin confirmación del cliente, contra 7 y 6 de las otras dos.
> Ese control está en el código, no en el prompt. Con audios, el piloto da 84,8 % de turnos exactos, pero todavía es
> preliminar. Operarlo con 60 pedidos por día cuesta unos 39 dólares por mes, contando el servidor.

### 8. Limitaciones y cierre · 1:15

> Lo que todavía no resolvimos: de las 16 hojas, usamos 8 para elegir el modelo y guardamos 8 para medirlo una sola
> vez, sin tocar nada. En esas 8, Terra queda apenas arriba del filtro del 2 %, por un solo renglón: hacen falta más
> hojas. En una hoja real de 27 renglones no leyó mal ninguna cantidad, pero quedaron unas 20 preguntas: ahora el
> problema ya no es leer la foto, sino armar bien el renglón antes de buscarlo. Al audio le falta revisión humana, y
> por ahora solo usamos Telegram.
>
> *(Si sobra tiempo, clic en "qué aprendimos".)* Nos llevamos dos cosas: un benchmark propio dice más que un ranking
> general, y lo que el negocio no puede arriesgar se valida en código, no en el prompt.
>
> En resumen: el LLM lee, el catálogo valida y el cliente confirma. ¿Preguntas?

---

## Preguntas probables y dónde está la respuesta

| Pregunta | Quién responde | Dónde |
|---|---|---|
| ¿Cómo está armado el agente? | Fernando | Apéndice: arquitectura y cómo decide el agente |
| ¿Por qué no usaron embeddings? | Fernando | Apéndice: búsqueda tolerante (recall@3 de 0,943, sin LLM) |
| ¿Cómo se calcula S? ¿Por qué 2 %? | Federico | `docs/spec/benchmark-manuscritos.md` |
| ¿Por qué no un modelo local? | Federico | Diapositiva 6: S entre 0,46 y 0,56, y JSON inválido |
| ¿De dónde sale el costo? | Pablo | Apéndice: costos en detalle |
| ¿Qué pasa si el modelo inventa un producto? | Pablo | Apéndice: alcance y riesgos (solo entran los SKU que devuelven las tools) |
