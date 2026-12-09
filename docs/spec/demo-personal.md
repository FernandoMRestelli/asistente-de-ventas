# Demo personal: sesiones anónimas y datos temporales

## Objetivo

Cada visitante prueba el asistente con una base de ejemplo propia, sin cuentas ni correo.
Sus pedidos confirmados aparecen solamente en su dashboard. Esta demo es independiente
de los pedidos operativos y del Modo Demo compartido del PR #155.

| ID | Requisito |
|---|---|
| RF-188 | `PUBLIC_DEMO_ENABLED=false` por defecto. Al habilitarlo, `POST /demo/api/session` crea una sesión aleatoria en cookie HttpOnly/SameSite Strict (Secure en HTTPS), sin admitir identificadores elegidos por el cliente. Cada sesión tiene SQLite, checkpoints y CSV propios y una copia del catálogo ficticio versionado; nunca usa Sheets, archivos de producción, alertas Telegram o MLflow. |
| RF-189 | El dashboard privado de la sesión contiene 20 pedidos ficticios iniciales y los que confirme el visitante; muestra pedidos, stock y métricas de solo lectura. Los datos y las reservas de stock de otras sesiones son inaccesibles. Las APIs de operador mantienen su autenticación. |
| RF-190 | `POST /demo/api/end` elimina la sesión, sus archivos y la cookie. Vence a los 30 minutos sin actividad y, como máximo, a las 2 horas (configurables). Un proceso periódico elimina vencidas cada minuto; al volver a encender el servicio se limpian vencidas. Cerrar una pestaña no garantiza un aviso: el vencimiento es el mecanismo de respaldo. |

## Contratos y límites

- Las rutas están desactivadas con `404` si no se habilita la demo.
- `GET /demo/api/session`: estado y vencimiento; cookie inválida/inexistente/vencida: `410`.
- `GET /demo/api/dashboard`: resumen, últimos pedidos (distingue ejemplo/propios) y stock; sin acceso por ID ajeno.
- En un proxy HTTPS, configurar `PUBLIC_DEMO_ORIGIN=https://<servicio>.onrender.com`;
  se valida el origen canónico y se fija Secure aunque el salto interno del proxy sea HTTP.
- Todas las respuestas son `Cache-Control: no-store`. Las mutaciones exigen mismo origen
  (Origin o Referer coincidente; sin ambos: 403) y JSON. No hay CORS abierto ni acciones administrativas.
- Hasta 20 sesiones activas, 20 turnos por sesión y 100 turnos diarios globales, por defecto.
  El cupo se guarda en disco y no se reinicia al terminar una prueba. No equivale a un límite monetario.
- La limpieza espera a que termine el uso de una sesión antes de borrar sus bases y checkpoints.
- El chat web y la portada se definen en RF-191 a RF-196; audio e imágenes limitados, en RF-202 a RF-205. No incluye atención humana en vivo.
- Los visitantes deben usar pedidos ficticios. La sesión no genera una cuenta ni es anónima frente al proveedor
  del modelo: el texto de las consultas que se envíen al agente se procesa con el proveedor configurado.

| CA | Comprobación |
|---|---|
| CA-320 | Dos cookies independientes tienen sus propios ejemplos y pedidos; una no ve la otra ni la base operativa. |
| CA-321 | Terminar elimina archivos y revoca la cookie; reutilizarla no recrea una sesión ni recupera pedidos. |
| CA-322 | La inactividad y el plazo absoluto vencen la sesión; la limpieza física elimina los archivos, incluso tras reinicio. |
| CA-323 | Se rechazan mutaciones desde otro origen, cookies inventadas y accesos a la demo apagada; la gestión sigue protegida. |
| CA-324 | Los contextos concurrentes aíslan configuración, bases, checkpoints, stock y CSV; los cupos sobreviven a nuevas sesiones y reinicios. |

Pruebas: `tests/test_demo_personal.py`. Todos los datos son sintéticos y se usan modelos falsos, sin llamadas pagas.
