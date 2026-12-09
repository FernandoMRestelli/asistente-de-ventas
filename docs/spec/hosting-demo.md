# Spec · Hosting remoto de demo en Render (`RF-184` a `RF-186`, `CA-314` a `CA-317`)

> **Estado:** implementado (`RF-184` a `RF-186`, `CA-314` a `CA-317`).
> **Motivación (Issue #154):** permitir desplegar una demo 100 % remota en Render Free (Dashboard Operativo + Bot de Telegram por webhook + MLflow UI remoto) con acceso protegido por usuario y contraseña, sin afectar el comportamiento de desarrollo local ni el de producción (`docker-compose.prod.yml`).

---

## 1. Requisitos funcionales

| ID | Requisito |
|---|---|
| RF-184 | **Acceso con usuario y contraseña por HTTP Basic Auth en demo remota:** cuando `DEMO_AUTH_USER` y `DEMO_AUTH_PASSWORD` están configurados y `APP_ENV != "production"`, las rutas de interfaz y gestión (`GET /`, `GET /dashboard/ui`, `GET /dashboard/app`, `/dashboard/*` y `/orders/*`) exigen HTTP Basic Auth válido (`secrets.compare_digest` en bytes) devolviendo `401` con `WWW-Authenticate: Basic realm="Norma Demo"` ante credenciales faltantes o inválidas. `GET /health` y `POST /webhook/telegram` (protegido por `X-Telegram-Bot-Api-Secret-Token`) quedan excluidos. `require_operator` acepta el Basic Auth válido sin requerir además `X-Operator-Token`. Si las variables están vacías o `APP_ENV=production`, se ignora y sigue rigiendo exclusivamente `OPERATOR_TOKEN`. |
| RF-185 | **Redirección raíz y auto-seed demo en disco efímero:** `GET /` redirige a `/dashboard/ui`. Al iniciar la API (`lifespan`), si `DEMO_AUTO_SEED=true` y `APP_ENV != "production"` y el Modo Demo aún no está activo, se invoca automáticamente `dashboard_service.enable_demo_mode(ordenes=600, semilla=42)` para repoblar la base tras cualquier reinicio o *cold start* en hosting efímero (sin pisar órdenes reales si existieran). Con `APP_ENV=production` se ignora por completo. |
| RF-186 | **Bloqueo de Reset y banner informativo en demo pública:** con `DEMO_DISABLE_RESET=true`, `POST /dashboard/dev/reset` responde `403 Forbidden` sin borrar datos y `GET /dashboard/demo/status` informa `reset_enabled: false` (la UI oculta el botón `Reset`). Además, `GET /dashboard/demo/status` expone `demo_telegram_bot` (de `DEMO_TELEGRAM_BOT_USERNAME`), `demo_mlflow_url` (de `DEMO_MLFLOW_PUBLIC_URL`) y `demo_auth_active` para que el Dashboard muestre un banner con el enlace directo al bot de Telegram y a MLflow remoto. |

El servicio MLflow de la demo exige autenticación tanto en las rutas Flask como en las rutas
nativas ASGI, incluida la recepción de trazas OpenTelemetry (`POST /v1/traces`). Se usa la
factoría de autenticación de MLflow en modo Uvicorn, que instala también sus permisos ASGI;
no se envuelve una aplicación Flask autenticada con una FastAPI sin ese middleware.

---

## 2. Criterios de aceptación

| ID | Dado | Cuando | Entonces | RF | Test |
|---|---|---|---|---|---|
| CA-314 | `APP_ENV=development` con `DEMO_AUTH_USER` y `DEMO_AUTH_PASSWORD` configurados | Se consultan `GET /dashboard/ui`, `GET /dashboard/summary` y `GET /health` con y sin Basic Auth | `/dashboard/ui` y `/dashboard/summary` devuelven `401` (`WWW-Authenticate: Basic`) sin credenciales o con clave incorrecta y `200` con Basic Auth válido; `/health` devuelve `200` sin credenciales | RF-184 | `tests/test_hosting_demo.py::test_basic_auth_protege_dashboard_y_permite_health` |
| CA-315 | `APP_ENV=production` con `DEMO_AUTH_USER`/`DEMO_AUTH_PASSWORD` y `DEMO_AUTO_SEED=true` | Se consulta `/dashboard/summary` con Basic Auth y se ejecuta el auto-seed de arranque | Basic Auth no sustituye a `OPERATOR_TOKEN` (`401`) y el auto-seed no inserta órdenes demo en la base | RF-184, RF-185 | `tests/test_hosting_demo.py::test_produccion_ignora_basic_auth_y_auto_seed` |
| CA-316 | `APP_ENV=development` con `DEMO_AUTO_SEED=true` | Se pide `GET /` y se corre el auto-seed dos veces | `GET /` redirige a `/dashboard/ui`; la primera corrida siembra órdenes demo y la segunda es idempotente sin duplicar | RF-185 | `tests/test_hosting_demo.py::test_redirect_raiz_y_auto_seed_idempotente` |
| CA-317 | `APP_ENV=development` con `DEMO_DISABLE_RESET=true`, `DEMO_TELEGRAM_BOT_USERNAME` y `DEMO_MLFLOW_PUBLIC_URL` | Se llama `POST /dashboard/dev/reset` y `GET /dashboard/demo/status` | `/dev/reset` responde `403` sin borrar datos; `/demo/status` devuelve `reset_enabled=False` junto con el bot y la URL de MLflow | RF-186 | `tests/test_hosting_demo.py::test_disable_reset_y_metadata_demo_status` |

**Regresión de RF-184 / CA-314 (MLflow):** el arranque de `Dockerfile.mlflow` devuelve `401`
sin credenciales o con clave incorrecta en la UI, la API de experimentos y `POST /v1/traces`.
Con credenciales válidas, la UI y la recepción de una traza sintética devuelven `200`.
La comprobación usa bases temporales, sin red, claves reales ni llamadas a modelos
(`tests/test_mlflow_demo_auth.py`).
