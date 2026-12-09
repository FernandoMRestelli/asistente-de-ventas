# Catálogo de ayuda en el chat de demo

| ID | Requisito |
|---|---|
| RF-200 | El chat muestra un catálogo lateral con buscador local, presentación, precio y stock de su sandbox. Elegir Usar producto prepara una línea en el mensaje sin enviarla, llamar al LLM ni confirmar el pedido. Conserva el texto previo y permite cambiar cantidades. Nunca consulta el catálogo operativo o Google Sheets. |
| RF-201 | Explicar que la versión completa interpreta audios y listas escritas a mano con modelos especializados de imagen y audio; la disponibilidad de adjuntos depende de RF-202 a RF-205 y los lectores configurados. La portada presenta los últimos modelos de IA como asistentes de ventas conectados con catálogo, precios, stock y herramientas, integrables con canales conversacionales. Distingue las integraciones posibles del chat web disponible en la demo. Mantener los estilos y la adaptación móvil. |

`GET /demo/api/catalog` exige la sesión anónima y devuelve solo nombre, marca,
presentación, precio y stock del catálogo ficticio de esa prueba. No incluye notas,
claves, rutas, proveedores ni datos de clientes. No consume cupo de turnos ni IA.
Tras confirmar un pedido, el panel refresca el stock de esa sesión. Al terminar se limpia
el catálogo visible. Se muestran hasta 12 opciones por búsqueda, con variedad de marcas
al abrir, disponibilidad y estados de carga/error/sin resultados. No modifica las reglas
de búsqueda del agente ni incorpora imágenes de productos. Los adjuntos de clientes se definen en RF-202 a RF-205.

El fondo aprobado se incorpora en la portada, el chat, el dashboard y Seguimiento MLFlow como imagen sintética local, optimizada a
JPEG (menos de 100 KB), sin marcas ni personas. Paneles claros preservan legibilidad de textos, tablas y métricas y el
color de fondo sirve de alternativa si la imagen no carga. No se usa el render de UI como
fondo: el asset contiene únicamente la escena de cosmética. El hook permite exclusivamente
`frontend/src/Demo/cosmetica-background.jpg`; mantiene bloqueada cualquier otra imagen
fuera de tests. No hay fotos de clientes ni imágenes de productos presentadas como reales.

| CA | Criterio |
|---|---|
| CA-334 | El catálogo solo funciona con cookie válida, no llama al modelo, no consume turnos y toma precio/stock de la sesión aislada. Otra sesión conserva sus valores al confirmar una orden. |
| CA-335 | El chat incluye buscador y productos accionables; elegir agrega texto sin enviar y sin borrar el borrador; terminar limpia el panel. Textos seguros, sin innerHTML. |
| CA-336 | La demo aclara alcance de texto y capacidad multimodal de la versión completa; la portada incorpora la propuesta de valor y mantiene la confirmación explícita. |

Pruebas: `tests/test_demo_chat_catalog.py`, navegador con modelo simulado y sin llamadas pagas.
