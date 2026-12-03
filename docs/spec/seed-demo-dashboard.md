# Spec · Seeder reproducible de base demo para el Dashboard (`internal/cargar_demo_dashboard.py`)

> **Estado:** implementado (`RF-177`, `RF-181` a `RF-183`, `CA-300` a `CA-303`, `CA-308` a `CA-313`).
> **Dependencia:** pensado para operar junto a las vistas de derivaciones de #148 (`RF-170` a `RF-176`).

---

## 1. Requisitos funcionales

| ID | Requisito |
|---|---|
| RF-177 | `python -m internal.cargar_demo_dashboard [--ordenes N] [--semilla S] [--limpiar] [--si]` siembra una base local reproducible (`data/norma.db` y `data/checkpoints.db`) con órdenes históricas desde 2024 hasta hoy usando exclusivamente `data_example/catalogo_test.csv`, salones ficticios sin PII y canales del MVP (`telegram` y `web`, D-53). Todas las órdenes demo se marcan con `sheets_synced=True` para no sincronizarse con Google Sheet 2, las históricas con `stock_applied=True` para no agotar stock durante pruebas en vivo, y los pedidos nuevos creados en vivo por encima continúan la secuencia (`ORD-0601`…) sin colisiones. El comando rechaza ejecutarse si `APP_ENV=production` y exige confirmación interactiva cuando se pasa `--limpiar` (salvo que se confirme explícitamente con `--si`). |
| RF-181 | El Dashboard (`/dashboard/ui`) ofrece un botón **Descargar Excel** en la pestaña Pedidos (en todos los entornos) que descarga el `.xlsx` generado al vuelo por `GET /orders/export` usando el token de operador. |
| RF-182 | Solo cuando `APP_ENV == "development"`, el Dashboard expone un **Modo Demo no destructivo** (`GET /dashboard/demo/status`, `POST /dashboard/demo/enable`, `POST /dashboard/demo/disable`): activar inserta órdenes con prefijo `DEMO-0001..` (`source="demo"`, `sheets_synced=True`, `stock_applied=True`) y 4 conversaciones demo (`telegram:demo-*`) sin modificar ni borrar órdenes reales (`ORD-*`); desactivar elimina exclusivamente los registros demo y deja intactas las órdenes y conversaciones reales. Fuera de `development`, los endpoints responden `403 Forbidden` y la UI no muestra los controles. |
| RF-183 | Solo cuando `APP_ENV == "development"`, el Dashboard expone un **Reset de pruebas** (`POST /dashboard/dev/reset`) que exige `{"confirm": "BORRAR"}`: limpia las tablas locales de SQLite (`orders`, `order_items`, `order_events`, `order_leftovers`, `drafts`, `conversations`, `processed_messages`), `checkpoints.db`, los CSV locales (`ORDERS_FILE` y `ORDER_LINES_FILE`, conservando su fila de encabezados) y las filas de datos de Google Sheet 2 (y `ORDER_LINES_WORKSHEET` si está configurada, conservando la fila 1 de encabezados). Fuera de `development` responde `403 Forbidden`. |

---

## 2. Criterios de aceptación

| ID | Dado | Cuando | Entonces | RF | Test |
|---|---|---|---|---|---|
| CA-300 | Entorno de desarrollo aislado con `catalogo_test.csv` | Se corre `cargar_demo(ordenes=60, semilla=42, limpiar=True)` y luego se confirma un pedido real en vivo | Se cargan 60 órdenes desde 2024 con `sheets_synced=True`, 4 conversaciones demo legibles desde el Dashboard y el pedido en vivo entra como `ORD-0061` sin colisión | RF-177 | `tests/test_cargar_demo_dashboard.py::test_cargar_demo_pobla_ordenes_multianio_y_permite_pedidos_en_vivo` |
| CA-301 | `APP_ENV=production` | Se invoca `cargar_demo(...)` | Eleva `RuntimeError` y no modifica la base | RF-177 | `tests/test_cargar_demo_dashboard.py::test_cargar_demo_rechaza_produccion` |
| CA-302 | Una base con órdenes previas y CLI invocado con `--limpiar` sin `--si` | El usuario responde «n» (o vacío) a la confirmación interactiva | `main` devuelve código distinto de 0 y conserva intactos los datos existentes; con `--si` sí limpia y carga | RF-177 | `tests/test_cargar_demo_dashboard.py::test_limpiar_pide_confirmacion_salvo_con_flag_si` |
| CA-303 | Base sembrada por `cargar_demo` | Se inspeccionan los canales de las órdenes y conversaciones generadas | Solo usa canales del MVP (`telegram` y `web`), sin `whatsapp` (D-53) | RF-177 | `tests/test_cargar_demo_dashboard.py::test_cargar_demo_usa_solo_canales_del_mvp` |
| CA-308 | Dashboard cargado con una orden real `ORD-0001` en `APP_ENV=development` | Se llama a `POST /dashboard/demo/enable` y luego `POST /dashboard/demo/disable` | Al activar coexisten `ORD-0001` y las órdenes `DEMO-*` (con `sheets_synced=True`) y 4 conversaciones demo; al desactivar se borran solo las `DEMO-*` y conversaciones demo, y `ORD-0001` queda intacta | RF-182 | `tests/test_dashboard_demo_reset.py::test_modo_demo_no_destructivo_conserva_ordenes_reales` |
| CA-309 | `APP_ENV=production` | Se llama a `POST /dashboard/demo/enable`, `/disable` o `POST /dashboard/dev/reset` | Todos devuelven `403 Forbidden` y `GET /dashboard/demo/status` informa `dev_tools_enabled=False` | RF-182, RF-183 | `tests/test_dashboard_demo_reset.py::test_herramientas_dev_bloqueadas_en_produccion` |
| CA-310 | `APP_ENV=development` y `POST /dashboard/dev/reset` sin `"confirm": "BORRAR"` | Se envía confirmación vacía o distinta | Devuelve `422` y no borra ningún registro | RF-183 | `tests/test_dashboard_demo_reset.py::test_reset_exige_confirmacion_borrar` |
| CA-311 | `APP_ENV=development` con órdenes en SQLite, filas en `pedidos.csv` / `pedidos_lineas.csv` y filas en Google Sheet 2 | Se llama a `POST /dashboard/dev/reset` con `{"confirm": "BORRAR"}` | SQLite queda vacía, los CSV conservan solo la fila 1 de encabezados y Sheet 2 conserva solo la fila 1 de encabezados | RF-183 | `tests/test_dashboard_demo_reset.py::test_reset_limpia_sqlite_csv_y_sheet2_conservando_encabezados` |
| CA-312 | Dashboard servido en `/dashboard/ui` | Se inspecciona la interfaz | Incluye botón de descarga Excel conectado a `/orders/export` y controles de Modo Demo y Reset condicionados a `dev_tools_enabled` | RF-181, RF-182, RF-183 | `tests/test_dashboard_demo_reset.py::test_dashboard_ui_expone_export_demo_y_reset` |
| CA-313 | Base reseteada tras `POST /dashboard/dev/reset` | Se consulta `GET /orders/export` con token de operador | Devuelve `200` con un archivo `.xlsx` válido que contiene las hojas «Órdenes» y «Líneas» con encabezados | RF-181, RF-183 | `tests/test_dashboard_demo_reset.py::test_export_excel_funciona_tras_reset` |
