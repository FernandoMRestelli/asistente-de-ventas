# Guía de despliegue: Demo remota en Render Free (Issue #154)

Esta guía explica cómo levantar la demo 100 % remota de Norma en **Render Free** (US\$ 0 de hosting) con **usuario y contraseña** para el Dashboard Operativo y MLflow UI, más el bot de Telegram funcionando por webhook.

> **Importante:** ninguna credencial (`LLM_API_KEY`, `TELEGRAM_BOT_TOKEN`, contraseñas) se guarda en Git. Todo se carga como variables de entorno privadas en el panel de Render.

---

## 1. Preparación previa (2 minutos)

1. Crear un bot dedicado en `@BotFather` (ej. `@norma_demo_tp_bot`) para no chocar con `telegram_polling` local.
2. Configurar un **Hard Limit** en OpenAI (ej. **US\$ 5/mes**) sobre la API key que se use para la demo.
   - Si nadie le escribe al bot, el consumo es **US\$ 0,00** (abrir el Dashboard o MLflow no llama a OpenAI).

---

## 2. Desplegar el Blueprint en Render

1. En [Render](https://dashboard.render.com/) elegir **New → Blueprint** y conectar este repositorio (`render.yaml`).
2. Render creará dos Web Services en plan **Free**:
   - **`norma-demo`**: FastAPI + Dashboard (`/dashboard/ui`) + Webhook de Telegram (`/webhook/telegram`).
   - **`norma-mlflow`**: MLflow UI con Basic Auth (`Dockerfile.mlflow`).
3. Cargar las variables privadas (`sync: false`) en Render:
   - **En `norma-mlflow`:** `MLFLOW_ADMIN_USER` y `MLFLOW_ADMIN_PASSWORD` *(mínimo 12 caracteres, exigido por MLflow 3.18)*.
   - **En `norma-demo`:**
     - `DEMO_AUTH_USER` y `DEMO_AUTH_PASSWORD` (usuario y contraseña para abrir el Dashboard; pueden coincidir con los de MLflow).
     - `OPERATOR_TOKEN` (token interno de respaldo).
     - `LLM_API_KEY`, `LLM_VISION_API_KEY`, `AUDIO_API_KEY` (tu clave de OpenAI).
     - `TELEGRAM_BOT_TOKEN` y `TELEGRAM_WEBHOOK_SECRET` (cadena aleatoria de 24–32 caracteres `[A-Za-z0-9_-]`).
     - `DEMO_TELEGRAM_BOT_USERNAME` (sin `@`, ej. `norma_demo_tp_bot`).
     - `DEMO_MLFLOW_PUBLIC_URL` y `MLFLOW_TRACKING_URI` = URL pública de `norma-mlflow` (ej. `https://norma-mlflow.onrender.com`).
     - `MLFLOW_TRACKING_USERNAME` y `MLFLOW_TRACKING_PASSWORD` = las mismas credenciales de `norma-mlflow`.
     - `DASHBOARD_PUBLIC_URL` = `https://<tu-norma-demo>.onrender.com/dashboard/ui`.

---

## 3. Registrar el Webhook de Telegram (1 comando)

Una vez que `norma-demo` responda `{"status":"ok"}` en `https://<tu-norma-demo>.onrender.com/health`, ejecutar una sola vez:

```bash
curl -X POST "https://api.telegram.org/bot<TELEGRAM_BOT_TOKEN>/setWebhook" \
  -H "Content-Type: application/json" \
  -d '{"url":"https://<tu-norma-demo>.onrender.com/webhook/telegram","secret_token":"<TELEGRAM_WEBHOOK_SECRET>"}'
```

---

### Verificación rápida post-despliegue

1. **Healthcheck y protección de MLflow:**
   - `curl -s https://<tu-norma-demo>.onrender.com/health` debe responder `{"status":"ok"}`.
   - `curl -i -X POST https://<tu-norma-mlflow>.onrender.com/v1/traces` (sin credenciales) debe devolver `401`.
2. **Estado del webhook de Telegram:**
   - `curl -s https://api.telegram.org/bot<TELEGRAM_BOT_TOKEN>/getWebhookInfo` debe mostrar la URL de Render sin `last_error_message`.
3. **Trazas end-to-end:** enviar un mensaje de prueba al bot dedicado y confirmar que el turno aparece en la pestaña **Traces** del experimento `norma-agente` en `norma-mlflow`.

---

## 4. Comportamiento esperado en Render Free

- **Acceso directo:** abrir `https://<tu-norma-demo>.onrender.com/` pide usuario y contraseña (HTTP Basic Auth) y redirige directo a `/dashboard/ui` sin mostrar el modal de Token.
- **MLflow protegido:** tanto la interfaz como las rutas ASGI que reciben trazas exigen las credenciales de MLflow. Un `POST /v1/traces` sin autenticación debe devolver `401`; la aplicación envía las trazas usando `MLFLOW_TRACKING_USERNAME` y `MLFLOW_TRACKING_PASSWORD`.
- **Datos temporales:** Render Free no conserva el disco al reiniciar, redesplegar o suspender el servicio. Se pueden perder los pedidos de prueba y las trazas; el auto-seed solo recupera los datos ficticios iniciales.
- **Auto-seed tras cold start:** si el servicio duerme tras 15 min de inactividad, al despertar vuelve a poblar automáticamente los 600 pedidos `DEMO-*` y 4 derivaciones (`DEMO_AUTO_SEED=true`), y el botón `Reset` queda bloqueado (`DEMO_DISABLE_RESET=true`).
- **Trazas sin PII:** como `TELEGRAM_ALLOWED_USER_IDS=*`, `MLFLOW_TRACE_TEXT` queda forzado en `false` (`RF-166`).

---

## 5. Apagado al finalizar la evaluación

Cuando termine el período de evaluación (~2 semanas):
1. Eliminar el webhook: `curl -X POST "https://api.telegram.org/bot<TELEGRAM_BOT_TOKEN>/deleteWebhook"`.
2. Suspender/eliminar `norma-demo` y `norma-mlflow` en el panel de Render.
3. Revocar la API key temporal en OpenAI.
