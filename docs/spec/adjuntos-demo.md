# Audio e imágenes en el chat web personal

| ID | Requisito |
|---|---|
| RF-202 | La demo permite adjuntar una imagen JPEG, PNG o WebP de hasta 5 MiB/12 megapíxeles, o un audio Ogg, MP3, M4A, WAV o WebM de hasta 2 MiB y 60 segundos. El navegador permite grabar con permiso explícito del micrófono, detener, escuchar, quitar y enviar; grabar no envía. La imagen tiene vista previa local. Solo un adjunto por turno, con epígrafe opcional de hasta 4000 caracteres. |
| RF-203 | El servidor valida cookie, origen, JSON limitado a 7 MiB, UUID, formato real, dimensiones y duración antes de llamar modelos. FFmpeg decodifica audio sin red, por pipes o memoria anónima seekable para M4A en Linux/Docker, con límite de tiempo y duración; se entrega WAV mono 16 kHz al transcriptor existente. Se usan AUDIO_* y LLM_VISION_* configurados en el servidor, sin pedir claves al visitante. La demo pública admite los proveedores remotos de visión, evitando cargar modelos locales en Render Free. Se informa cuando una capacidad no está configurada. |
| RF-204 | El adjunto entra al servicio de conversación y al grafo existentes dentro del sandbox de la cookie, con origen audio/imagen. No cambia la confirmación explícita ni las reglas de pedidos. Cuota antes de cualquier llamada paga; UUID y contenido idénticos devuelven la respuesta anterior sin transcribir/leer otra vez, distinto contenido da 409. Comparte los dos lugares simultáneos con texto. Los bytes viven solo durante el turno (M4A usa un temporal privado eliminado en finally fuera de Linux) y no se publican, registran en logs ni guardan en SQLite/CSV. Historial conserva únicamente marcador, epígrafe y respuesta. La interpretación se guarda en el estado privado de conversación y vence/se elimina con la prueba. |
| RF-205 | Seguimiento MLFlow personal distingue el uso del agente del preprocesamiento: informa tipo, proveedor, modelo, duración de audio o tokens de visión cuando se reportan, y estado de lectura. Nunca presenta consumo desconocido como cero ni estima dólares. No publica texto ni binarios en las trazas. |

No se añaden servicios pagos de hosting, almacenamiento externo ni otra identidad. Los modelos sí consumen la cuota/saldo configurado. Los topes de mensajes son una cota de uso, no un límite monetario. Render Free conserva sus restricciones de RAM/CPU, arranque y disco efímero. Para la grabación se requiere HTTPS o localhost y MediaRecorder; si el navegador no lo admite o se deniega permiso, permite adjuntar un archivo.

`POST /demo/api/attachments` recibe JSON `{request_id, kind, mime, data, caption}`; `data` es base64 estricto, nunca URL o ruta. Los nombres originales no se envían. `GET /demo/api/capabilities` expone solo booleanos y límites. El transporte de bytes está ligado al contexto de la operación actual y nunca resuelve direcciones del visitante.

| CA | Criterio verificable |
|---|---|
| CA-337 | Audio e imagen usan lectores simulados pero conversación/grafo reales, mantienen modificaciones y requieren confirmación. Orden e historial visibles solo en su cookie. |
| CA-338 | Sesión vencida/ajena, origen externo, payload excesivo, base64 inválido, campos desconocidos, formatos no admitidos, imágenes enormes y audio largo/corrupto se rechazan antes del proveedor. No se admite URL/ruta ni se escriben binarios. |
| CA-339 | Reintentar el mismo UUID no duplica lector, agente, cuota ni orden; cambiar bytes/epígrafe/tipo con el mismo UUID da 409. Cuota agotada evita transcripción/visión. Capacidades deshabilitadas se explican sin llamar modelos. |
| CA-340 | UI permite elegir/quitar/previsualizar, grabar/escuchar/detener, muestra límites, espera y errores, preserva el adjunto al reintentar y limpia streams/object URLs al terminar. Seguimiento separa preprocesamiento de tokens del agente. |

Pruebas sin llamadas pagas: `tests/test_demo_attachments.py`; verificación de decodificación FFmpeg con audio sintético, sin voz real.
