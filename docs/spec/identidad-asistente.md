# Identidad visible: Asistente de ventas

## Objetivo y alcance

Presentar el producto como **Asistente de ventas** en la atención del cliente, el dashboard
y la documentación de inicio. Se conserva el repositorio y los identificadores técnicos
existentes (clases, nombres de bases, roles serializados y claves de almacenamiento del navegador).
Los benchmarks y las presentaciones anteriores son evidencia histórica y no se reescriben.
El nombre y la descripción del bot en Telegram se cambian por separado en BotFather.

| ID | Requisito |
|---|---|
| RF-187 | El dashboard y la API se identifican como Asistente de ventas; el prompt del agente, el sub-loop y los mensajes fijos dejan de presentar a Norma como identidad del asistente. No cambia el catálogo, la confirmación ni la persistencia. |

| ID | Criterio | Prueba |
|---|---|---|
| CA-318 | La UI y el título OpenAPI muestran Asistente de ventas; el rol técnico `norma` conserva compatibilidad y se presenta con la etiqueta nueva. | `tests/test_dashboard.py::test_dashboard_ui_served`, `tests/test_api.py::test_identidad_publica_api` |
| CA-319 | El rechazo determinista fuera de tema coincide con el texto del prompt y no contiene la identidad anterior. | `tests/test_topic_filter.py::test_identidad_respuesta_fuera_de_tema` |
