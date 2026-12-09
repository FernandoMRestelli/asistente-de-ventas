# Chat web de la demo personal

La demo usa el agente existente por `conversation_service.handle_message`, en el sandbox
de RF-188 a RF-190. No abre Telegram ni pide datos personales o claves al visitante.

| ID | Requisito |
|---|---|
| RF-191 | `POST /demo/api/messages` acepta solo texto (1–4000 caracteres) e ID de reintento UUID; la identidad se toma de la cookie del servidor. Se rechazan adjuntos, IDs de cliente y cuerpos mayores de 16 KiB. Se aplican los mismos filtros y confirmación explícita que en el servicio de conversación existente. |
| RF-192 | Cada mensaje se registra en el sandbox con su respuesta. Repetir el mismo UUID y texto devuelve el resultado anterior sin volver a ejecutar el agente ni consumir cupo. Reutilizarlo con otro texto da 409. Hasta dos turnos de demo se procesan simultáneamente por proceso; el resto recibe 429 sin gastar cupo. |
| RF-193 | `/demo/chat` y `/demo/dashboard` comparten la cookie y el estilo de la presentación v6, con el nombre Asistente de ventas. La UI permite terminar la prueba y muestra el vencimiento, los turnos restantes, errores y si la sesión terminó. Renderiza mensajes como texto, sin ejecutar HTML. El dashboard muestra los ejemplos y pedidos propios, de solo lectura. |

El chat muestra: **Integrable con WhatsApp, Telegram y otros servicios de mensajería**.
Aclara que esa frase describe posibilidades de integración: esta demo usa chat web y
WhatsApp no es una conexión disponible en el MVP. Los adjuntos se incorporan en RF-202 a RF-205; no incluye atención humana en vivo.
Los visitantes deben usar pedidos ficticios; el texto llega al proveedor del modelo del servidor.
Las pestañas del mismo navegador comparten prueba; otras cookies tienen pruebas separadas.
No se usan `unload`/`beforeunload` para borrar: se vuelve a poder ver el pedido en el dashboard
y se borra con Terminar prueba o vencimiento. Un navegador que rechace cookies no puede usar la demo.

| CA | Prueba |
|---|---|
| CA-325 | Pedido, modificación y confirmación con modelo falso usan el grafo real; no hay orden antes de confirmar y solo aparece en el dashboard de su sesión. |
| CA-326 | Reintento idempotente; UUID con otro texto es 409; se aplican límites antes del modelo y no se aceptan IDs de otra persona ni adjuntos. |
| CA-327 | HTML/JS/CSS de chat y dashboard no contienen secretos ni abren Telegram; mensajes se insertan con textContent; botones terminar y navegar usan la misma sesión. |

Pruebas: `tests/test_demo_web_chat.py`. Sin llamadas pagas ni datos reales.
