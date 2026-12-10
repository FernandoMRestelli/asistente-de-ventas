# Seguimiento MLFlow: monitoreo por visitante

| ID | Requisito |
|---|---|
| RF-197 | La portada incorpora un cuarto acceso, Seguimiento MLFlow (`/demo/traces`), con el mismo estilo visual. Presenta exclusivamente turnos de la cookie actual: llamadas al modelo, proveedor/modelo, herramientas, skills, errores por código, latencia y tokens de entrada/salida. |
| RF-198 | El resumen proviene de `observabilidad.resumir`, el mismo que alimenta MLflow, pero se guarda en la SQLite del sandbox. No se consulta ni se publica el MLflow compartido, no se guardan prompts, argumentos o respuestas en el registro de trazas y no se envían conversaciones temporales a MLflow. Terminar o vencer elimina también estas trazas. |
| RF-199 | Tokens reportados por el proveedor, sin inventar estimaciones. Si hubo llamadas sin metadatos de uso se indica No informado; los totales incompletos se etiquetan parciales. Confirmaciones y filtros sin modelo muestran cero llamadas. Reintentar un mensaje ya resuelto no duplica la traza ni el consumo. |

La vista explica que se trata de trazabilidad personal, no de la UI global de MLflow.
No se estima costo monetario: depende del proveedor, modelo y tarifas vigentes. No se acepta
un ID de sesión enviado por el navegador para seleccionar otras trazas: se usa el sandbox de la cookie.

| CA | Verificación |
|---|---|
| CA-331 | Con dos visitantes, cada uno ve solo sus trazas; terminar revoca el acceso y elimina los registros. |
| CA-332 | Modelo falso con usage_metadata produce tokens exactos; sin metadata aparece uso desconocido y una confirmación sin LLM registra cero llamadas. |
| CA-333 | Cuarto acceso y navegación desde el chat/dashboard; no hay acceso ni iframe al MLflow compartido y el texto se renderiza de forma segura. |

Pruebas: `tests/test_demo_traces.py`. Sin llamadas pagas.
