# Plan de Mejora: Derivaciones a Atención Humana (RF-27 / RF-24)

## 1. Diagnóstico: cómo operan las derivaciones hoy

El ciclo de derivación ya está implementado de punta a punta en `develop`, con operación pasiva desde el Dashboard:

1. **Tres disparadores:** tool explícita `escalate_to_human` (`BR-08`), derivación determinística tras 2 fallas técnicas seguidas (`fallas_repetidas`), y tras 3 aclaraciones consecutivas sin borrador (`aclaraciones_repetidas`).
2. **Pre-activación cuidadosa (`internal/services/palabras_clave.py`):** detecta pedidos explícitos de humano (`es_pedido_humano`) o negociación comercial (`es_solicitud_comercial`), evitando derivar por preguntas generales de catálogo/negocio.
3. **Silencio de 24 h (`internal/services/conversation_service.py`):** el bot no responde mientras la conversación está en `derivada` (< 24 h) y guarda los mensajes entrantes del cliente en el checkpointer (con marcadores `[audio]` / `[imagen]`).
4. **Resolución desde el Dashboard (`internal/services/dashboard_service.py`, `frontend/src/Dashboard/index.html`):** separa `operator_notes` (interno) de `order_notes` (acuerdos operativos visibles en propuesta, orden y Sheet 2), autoriza `discount_percentage` con reconfirmación obligatoria y revierte BD + estado de LangGraph si falla Telegram o el commit.

---

## 2. Brechas detectadas

| Prioridad | Brecha actual | Impacto operativo | Mejora incluida |
|---|---|---|---|
| **Alta** | Sin notificación proactiva al operador (polling pasivo cada 60 s en el Dashboard). | Un cliente derivado puede quedar esperando horas sin que nadie del equipo lo note. | Alerta inmediata por Telegram al chat/grupo del equipo (`OPERATOR_TELEGRAM_CHAT_ID`). |
| **Alta** | Derivaciones vencidas (> 24 h) quedan colgadas en `status='derivada'`. | La cola del Dashboard acumula casos fantasma que ya expiraron. | Indicador de SLA / `is_expired` (> 24 h) y manejo de cola limpia. |
| **Media** | El modal de atención no muestra la propuesta vigente (ítems, subtotal y total). | Fricción y riesgo de error al autorizar descuentos (5%, 10%, 15%). | Tarjeta de propuesta vigente en `GET /dashboard/conversations/{id}` y vista previa de descuento en tiempo real en la UI. |
| **Media** | Sin historial de derivaciones atendidas en la UI (solo consulta `?state=derivada`). | No se puede auditar qué se resolvió ni revisar acuerdos anteriores. | Selector de filtro (`Pendientes` / `Resueltas` / `Historial`). |
| **Media** | Escenarios incompletos y preselección rígida: falta plantilla para producto no encontrado y reclamo, y el modal siempre preselecciona `descuento_volumen` (10 %). | Riesgo de ofrecer descuento por error al atender un reclamo o falla técnica. | Sumar escenarios `producto_no_encontrado` y `reclamo`, y preseleccionar automáticamente según `derivation_reason`. |
| **Media** | Consultas de producto del rubro no cargado (`BR-04`, `kind="fuera_de_catalogo"`) no avisan al equipo. | Oportunidad de venta perdida si el equipo no revisa los leftovers. | Alerta informativa **no bloqueante** al operador (sin pasar a `derivada` ni silenciar al bot). |

---

## 3. Criterio para «producto no encontrado» vs. «solicitud expresa del cliente»

- **Solicitud expresa del cliente:** ya funciona hoy (`es_pedido_humano` + `BR-08` → `escalate_to_human(reason="solicitud_humano")`). Con esta mejora además dispara la alerta inmediata por Telegram al operador.
- **Producto solicitado no detectado en catálogo (`BR-04`, RF-154 / RF-155):**
  - **No se deriva ni silencia automáticamente:** si un cliente pide 10 productos y 1 no está cargado (`a_consultar`), silenciar al bot 24 h bloquearía la confirmación de los otros 9 (y rompería RF-154/RF-155 y las evaluaciones `pedidos`/`adversariales`).
  - **Enfoque compatible con BR-04:**
    1. Cuando un turno termina en `kind="fuera_de_catalogo"` (el cliente pidió solo algo del rubro no cargado), enviar una **alerta informativa no bloqueante** al chat del operador sin silenciar al bot.
    2. Si el cliente pide hablar con una persona, deriva normalmente y el operador cuenta con la plantilla `producto_no_encontrado` en el Dashboard.

---

## 4. Cambios a implementar (Opción A + escenarios + alerta `fuera_de_catalogo`)

### 4.1 Spec primero (regla de `AGENTS.md`)
- `docs/spec/agente.md`: documentar los nuevos RF/CA para notificación al operador, alerta no bloqueante de `fuera_de_catalogo`, exposición de `pending_draft` y SLA/vencimiento en Dashboard.
- `CHANGELOG.md`: registrar el cambio dentro de `[Sin publicar]`.

### 4.2 Notificación proactiva al operador por Telegram
- `internal/config.py` y `.env.example`:
  - `operator_telegram_chat_id: str | None = None` (`OPERATOR_TELEGRAM_CHAT_ID`): ID de usuario o grupo interno de Telegram donde llegan las alertas. Vacío = desactivado.
  - `dashboard_public_url: str | None = None` (`DASHBOARD_PUBLIC_URL`): URL opcional para incluir el enlace directo al Dashboard.
- `internal/services/conversation_service.py`:
  - Al pasar una conversación a `derivada`, llamar a `_notify_operator_derivation(conversation_id, channel, reason)` en modo *best-effort* (un fallo de Telegram en la alerta nunca rompe la respuesta al cliente ni expone datos sensibles innecesarios).
  - Cuando `outcome.kind == "fuera_de_catalogo"`, enviar alerta informativa no bloqueante al mismo chat sin cambiar el estado ni silenciar al bot.

### 4.3 Contexto comercial, escenarios y cola limpia en el Dashboard
- `internal/schemas/dashboard_schema.py` y `internal/services/dashboard_service.py`:
  - Agregar `pending_draft` opcional en `ConversationDetailResponse` (ítems, subtotal, descuento actual, total y notas vigentes).
  - Agregar `waiting_minutes` e `is_expired` en `DashboardConversationItem` (calculados contra `conversation_timeout_hours`).
  - Extender `get_conversations(state=...)` para admitir `derivada`, `resuelta`, `abierta` o `todas` (historial de conversaciones con `derivation_reason` o `resolution_type`).
- `frontend/src/Dashboard/index.html`:
  - Filtro de estado en la pestaña Conversaciones (`Pendientes` / `Resueltas` / `Historial`).
  - Badge de espera/SLA en cada fila (`hace 12 min`, alerta visual > 2 h, o `vencida (>24h)`).
  - Tarjeta de **Propuesta vigente** en el modal con vista previa del total con descuento en tiempo real.
  - Nuevos escenarios y plantillas en `#convScenario` y `SCENARIO_TEMPLATES`:
    - `producto_no_encontrado`: *Consulta de producto no cargado / a pedido*
    - `reclamo`: *Atención de reclamo o devolución*
  - Preselección automática según `derivation_reason`:
    - `condicion_comercial` → `descuento_volumen`
    - `reclamo` → `reclamo`
    - `solicitud_humano` / `fallas_repetidas` / `aclaraciones_repetidas` → `mensaje_directo`
  - Texto dinámico en el botón del modal según checkboxes (*«Enviar mensaje (seguir atendiendo)»* / *«Enviar y reactivar bot»* / *«Enviar y cerrar caso»*).

---

## 5. Plan de verificación

### Pruebas automatizadas
- `ruff check .`
- `python -m pytest -q tests/test_resolucion_derivaciones.py tests/test_conversation.py tests/test_dashboard.py`
- Tests nuevos citando sus CA:
  - Envío de alerta al operador cuando `OPERATOR_TELEGRAM_CHAT_ID` está configurado; fallo de red/Telegram en la alerta no interrumpe el turno del cliente.
  - Alerta informativa en `fuera_de_catalogo` sin silenciar ni cerrar la conversación.
  - `GET /dashboard/conversations/{id}` devuelve `pending_draft` con subtotal/descuento/total.
  - Filtro de historial y cálculo de `waiting_minutes` / `is_expired` (> 24 h).

### Verificación manual
1. Derivar una conversación desde Telegram (*«pasame con un asesor, quiero descuento por bulto»*) y confirmar la alerta inmediata en el chat del operador.
2. Abrir `/dashboard/ui`, verificar el badge de SLA, la preselección según motivo y la tarjeta de propuesta vigente con vista previa del descuento.
3. Resolver con 10 % de descuento y reactivar el bot; validar desde Telegram que el cliente recibe el mensaje y la propuesta actualizada.
