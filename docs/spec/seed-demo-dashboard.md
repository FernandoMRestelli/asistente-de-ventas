# Spec · Seeder reproducible de base demo para el Dashboard (`internal/cargar_demo_dashboard.py`)

> **Estado:** implementado (`RF-177`, `CA-300` a `CA-303`).
> **Dependencia:** pensado para operar junto a las vistas de derivaciones de #148 (`RF-170` a `RF-176`).

---

## 1. Requisitos funcionales

| ID | Requisito |
|---|---|
| RF-177 | `python -m internal.cargar_demo_dashboard [--ordenes N] [--semilla S] [--limpiar] [--si]` siembra una base local reproducible (`data/norma.db` y `data/checkpoints.db`) con órdenes históricas desde 2024 hasta hoy usando exclusivamente `data_example/catalogo_test.csv`, salones ficticios sin PII y canales del MVP (`telegram` y `web`, D-53). Todas las órdenes demo se marcan con `sheets_synced=True` para no sincronizarse con Google Sheet 2, las históricas con `stock_applied=True` para no agotar stock durante pruebas en vivo, y los pedidos nuevos creados en vivo por encima continúan la secuencia (`ORD-0601`…) sin colisiones. El comando rechaza ejecutarse si `APP_ENV=production` y exige confirmación interactiva cuando se pasa `--limpiar` (salvo que se confirme explícitamente con `--si`). |

---

## 2. Criterios de aceptación

| ID | Dado | Cuando | Entonces | RF | Test |
|---|---|---|---|---|---|
| CA-300 | Entorno de desarrollo aislado con `catalogo_test.csv` | Se corre `cargar_demo(ordenes=60, semilla=42, limpiar=True)` y luego se confirma un pedido real en vivo | Se cargan 60 órdenes desde 2024 con `sheets_synced=True`, 4 conversaciones demo legibles desde el Dashboard y el pedido en vivo entra como `ORD-0061` sin colisión | RF-177 | `tests/test_cargar_demo_dashboard.py::test_cargar_demo_pobla_ordenes_multianio_y_permite_pedidos_en_vivo` |
| CA-301 | `APP_ENV=production` | Se invoca `cargar_demo(...)` | Eleva `RuntimeError` y no modifica la base | RF-177 | `tests/test_cargar_demo_dashboard.py::test_cargar_demo_rechaza_produccion` |
| CA-302 | Una base con órdenes previas y CLI invocado con `--limpiar` sin `--si` | El usuario responde «n» (o vacío) a la confirmación interactiva | `main` devuelve código distinto de 0 y conserva intactos los datos existentes; con `--si` sí limpia y carga | RF-177 | `tests/test_cargar_demo_dashboard.py::test_limpiar_pide_confirmacion_salvo_con_flag_si` |
| CA-303 | Base sembrada por `cargar_demo` | Se inspeccionan los canales de las órdenes y conversaciones generadas | Solo usa canales del MVP (`telegram` y `web`), sin `whatsapp` (D-53) | RF-177 | `tests/test_cargar_demo_dashboard.py::test_cargar_demo_usa_solo_canales_del_mvp` |
