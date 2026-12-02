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
| **Alta** | Sin notificación proactiva al operador (polling pasivo cada 60 s en el Dashboard). | Un cliente derivado puede quedar esperando horas sin que nadie del equipo lo note. | Alerta inmediata por Telegram al chat/grupo del equipo (`OPERATOR_TELEGRAM_CHAT_ID`), sin PII (RNF-03 / RNF-14). |
| **Alta** | Derivaciones vencidas (> 24 h) quedan colgadas en `status='derivada'` y reactivarlas vence la conversación nueva del cliente. | La cola acumula casos fantasma y reactivar un caso viejo puede pisar sin querer un pedido nuevo del cliente. | Indicador de SLA / `is_expired` (> 24 h), advertencia en el modal antes de reactivar y acción explícita de **«Archivar / Cerrar sin responder»**. |
| **Alta** | Sin visibilidad de derivaciones pendientes fuera de la pestaña *Conversaciones*. | Si el operador trabaja en *Pedidos* o *Resumen*, no advierte derivaciones activas. | Sumar `pending_derivations_count` y `expired_derivations_count` a `GET /dashboard/summary` y badge en la pestaña *Conversaciones*. |
| **Media** | Mensajes nuevos del cliente durante el silencio (`_record_silenced_message`) no actualizan visibilidad en la cola, y audios/fotos solo dejan `[audio]` / `[imagen]`. | El operador no advierte que el cliente volvió a escribir ni sabe qué dijo en un audio o foto mientras esperaba. | Exponer indicador de actividad/mensajes nuevos en `DashboardConversationItem` y transcribir/leer audios y fotos en silencio (Opción 2A, sin guardar binarios en disco, RNF-03). |
| **Media** | El modal de atención no muestra ni permite editar el carrito / propuesta vigente (ítems, subtotal y total). | Fricción y riesgo de error al autorizar descuentos (5%, 10%, 15%) o sustituir productos sin stock. | Editor interactivo de carrito en el modal (ver ítems + stock actual, modificar cantidades, eliminar y agregar productos con buscador desplegable por palabras clave) + recálculo en vivo de descuento y total. |
| **Media** | Sin historial de derivaciones atendidas en la UI (solo consulta `?state=derivada`). | No se puede auditar qué se resolvió ni revisar acuerdos anteriores. | Selector de filtro (`Pendientes` / `Resueltas` / `Historial`). |
| **Media** | Escenarios incompletos y preselección rígida: falta plantilla para producto no encontrado y reclamo, y el modal siempre preselecciona `descuento_volumen` (10 %). | Riesgo de ofrecer descuento por error al atender un reclamo o falla técnica. | Sumar escenarios `producto_no_encontrado` y `reclamo`, y preseleccionar automáticamente según `derivation_reason`. |
| **Media** | Consultas de producto del rubro no cargado (`BR-04`, motivo `a_consultar`) no avisan al equipo. | Oportunidad de venta perdida si el equipo no revisa los leftovers. | Alerta informativa **no bloqueante** al operador filtrada solo a **`a_consultar`** (excluyendo `fuera_del_rubro` para no generar ruido). |

---

## 3. Criterio para «producto no encontrado» vs. «solicitud expresa del cliente»

- **Solicitud expresa del cliente:** ya funciona hoy (`es_pedido_humano` + `BR-08` → `escalate_to_human(reason="solicitud_humano")`). Con esta mejora además dispara la alerta inmediata por Telegram al operador.
- **Producto solicitado no detectado en catálogo (`BR-04`, RF-154 / RF-155):**
  - **No se deriva ni silencia automáticamente:** si un cliente pide 10 productos y 1 no está cargado (`a_consultar`), silenciar al bot 24 h bloquearía la confirmación de los otros 9 (y rompería RF-154/RF-155 y las evaluaciones `pedidos`/`adversariales`).
  - **Filtro estricto contra ruido (PR #125):** la alerta informativa no bloqueante se dispara **únicamente cuando hay ítems con motivo `a_consultar`** (productos del rubro que no están cargados en catálogo), y **nunca por `fuera_del_rubro`** (comida, ferretería, etc.).
  - **Enfoque compatible con BR-04:**
    1. Cuando un turno tiene motivo `a_consultar` (ya sea en `kind="fuera_de_catalogo"` o como faltante dentro de una propuesta), enviar una **alerta informativa no bloqueante** al chat del operador sin cambiar el estado ni silenciar al bot.
    2. Si el cliente pide hablar con una persona, deriva normalmente y el operador cuenta con la plantilla `producto_no_encontrado` en el Dashboard.

---

## 4. Cambios a implementar

### 4.1 Spec primero (regla de `AGENTS.md`)
- `docs/spec/agente.md`: documentar los nuevos RF/CA para notificación al operador (y su política de privacidad RNF-03 / RNF-14), alerta no bloqueante solo para `a_consultar`, exposición de `pending_draft`, SLA/vencimiento + archivado seguro, actividad del cliente durante silencio y contadores en el summary del Dashboard.
- `CHANGELOG.md`: registrar el cambio dentro de `[Sin publicar]`.

### 4.2 Notificación proactiva al operador por Telegram (sin PII)
- `internal/config.py` y `.env.example`:
  - `operator_telegram_chat_id: str | None = None` (`OPERATOR_TELEGRAM_CHAT_ID`): ID de usuario o grupo interno de Telegram donde llegan las alertas. Vacío = desactivado. Documentar en `.env.example` cómo obtener el `chat_id` de un usuario o grupo.
  - `dashboard_public_url: str | None = None` (`DASHBOARD_PUBLIC_URL`): URL opcional para incluir el enlace directo al Dashboard.
- `internal/verificar_claves.py`:
  - Informar si `OPERATOR_TELEGRAM_CHAT_ID` está configurado (alertas al operador activas) o vacío (desactivadas).
- `internal/services/conversation_service.py`:
  - **Privacidad (RNF-03 / RNF-14):** las alertas enviadas a Telegram incluyen **únicamente `conversation_id`, `channel`, `derivation_reason` (o tipo de alerta `a_consultar`) y el enlace al Dashboard** si `DASHBOARD_PUBLIC_URL` está definido — **nunca** texto libre del cliente, teléfono ni nombre real.
  - Al pasar una conversación a `derivada`, llamar a `_notify_operator_derivation(conversation_id, channel, reason)` en modo *best-effort* (un fallo de Telegram en la alerta nunca rompe la respuesta al cliente).
  - Cuando un turno registra ítems con motivo `a_consultar` (y nunca por `fuera_del_rubro`), enviar alerta informativa no bloqueante al mismo chat sin cambiar el estado ni silenciar al bot.
  - En `_record_silenced_message`:
    - Registrar la marca de actividad del cliente durante el silencio sin reiniciar el reloj de vencimiento de 24 h de la derivación.
    - **Opción 2A (audios y fotos en silencio):** si el lector correspondiente está habilitado (`audio_enabled` / `llm_vision_provider`), pasar el mensaje por `message_service.preparar(message)` en modo *best-effort* para guardar el contenido legible (`[audio transcripto] ...` o `[imagen leída] ...`) en el checkpointer sin almacenar binarios en disco (RNF-03). Ante lector apagado o falla (ilegible/timeout/red), cae al marcador `[audio]` / `[imagen]` actual.

### 4.3 Contexto comercial, editor de carrito, escenarios, SLA y cola limpia en el Dashboard
- `internal/schemas/dashboard_schema.py` y `internal/services/dashboard_service.py`:
  - Agregar `pending_derivations_count` y `expired_derivations_count` en `DashboardSummary` (`GET /dashboard/summary`).
  - Agregar `pending_draft` opcional en `ConversationDetailResponse` (ítems con SKU, nombre, presentación, cantidad, precio unitario, subtotal, stock disponible neto, subtotal general, descuento actual, total y notas vigentes).
  - Agregar `items: list[DraftItemInput] | None = None` en `ConversationResolveRequest` (`sku`, `quantity >= 1`, `note` opcional) para que el operador pueda modificar cantidades, eliminar renglones o agregar productos desde el modal:
    - En backend, validar cada SKU y stock disponible neto contra el catálogo real (`422` si un SKU no existe o la cantidad supera el stock), tomar **siempre** el precio vigente del catálogo (nunca del frontend), crear o actualizar `DraftRecord` (`PENDING_CONFIRMATION`) —o descartarlo si se envía `items=[]`—, sincronizar el estado de LangGraph y reenviar la propuesta actualizada al cliente para reconfirmación obligatoria.
  - Agregar `waiting_minutes`, `is_expired` (calculados contra `conversation_timeout_hours`) y contador/indicador de mensajes nuevos del cliente durante el silencio (`silenced_messages_count` / `has_unread_client_messages`) en `DashboardConversationItem`.
  - Extender `get_conversations(state=...)` para admitir `derivada`, `resuelta`, `abierta` o `todas` (historial de conversaciones con `derivation_reason` o `resolution_type`), manteniendo 100 % de retrocompatibilidad con `?state=derivada`.
  - Soportar explícitamente el cierre/archivado sin envío de mensaje (`close_conversation=True`, `reactivate_bot=False`, `message=None`) para limpiar derivaciones vencidas sin escribirle tarde al cliente ni pisar conversaciones nuevas.
- `frontend/src/Dashboard/index.html`:
  - Badge numérico en la pestaña *Conversaciones* alimentado por `pending_derivations_count`.
  - Filtro de estado en la pestaña *Conversaciones* (`Pendientes` / `Resueltas` / `Historial`).
  - Badge de espera/SLA en cada fila (`hace 12 min`, alerta visual > 2 h, o `vencida (>24h)`) + indicador visual si el cliente volvió a escribir durante el silencio.
  - En el modal:
    - Advertencia visible si `is_expired == True` avisando que reactivar el bot cerrará cualquier conversación más nueva del cliente, y botón/acción rápida de **«Archivar sin responder»**.
    - **Editor interactivo de carrito / propuesta vigente:**
      - Muestra cada ítem del `pending_draft` con nombre, presentación, precio unitario, aviso si el stock disponible cambió durante la espera, control de cantidad (`-` / input / `+`), subtotal de línea y botón **Eliminar**. Si no hay propuesta armada todavía, muestra un aviso claro (*«Sin propuesta armada todavía; podés agregar productos acá o dejar el descuento/acuerdo pre-autorizado»*).
      - **Buscador desplegable para agregar productos:** input con búsqueda por palabras clave (nombre, marca, presentación o SKU sobre `GET /dashboard/stock`) que despliega coincidencias en vivo con precio y stock disponible neto, selector de cantidad y botón **Agregar** (si el SKU ya está en el carrito, suma la cantidad).
      - Recálculo en tiempo real de subtotal, descuento (`%` y monto) y total final.
    - Nuevos escenarios y plantillas en `#convScenario` y `SCENARIO_TEMPLATES`:
      - `producto_no_encontrado`: *Consulta de producto no cargado / a pedido*
      - `reclamo`: *Atención de reclamo o devolución*
    - Preselección automática según `derivation_reason`:
      - `condicion_comercial` → `descuento_volumen`
      - `reclamo` → `reclamo`
      - `solicitud_humano` / `fallas_repetidas` / `aclaraciones_repetidas` → `mensaje_directo`
    - Texto dinámico en el botón del modal según checkboxes (*«Enviar mensaje (seguir atendiendo)»* / *«Enviar y reactivar bot»* / *«Enviar y cerrar caso»* / *«Archivar sin responder»*).

---

## 5. Plan de verificación

### Pruebas automatizadas
- `ruff check .`
- `python -m pytest -q tests/test_resolucion_derivaciones.py tests/test_conversation.py tests/test_dashboard.py`
- Tests nuevos citando sus CA:
  - Envío de alerta al operador cuando `OPERATOR_TELEGRAM_CHAT_ID` está configurado (verificando ausencia de texto del cliente / PII); fallo de red/Telegram en la alerta no interrumpe el turno del cliente.
  - Alerta informativa solo para `a_consultar` (sin dispararse en `fuera_del_rubro`), sin silenciar ni cerrar la conversación.
  - `GET /dashboard/summary` devuelve `pending_derivations_count` y `expired_derivations_count`.
  - `GET /dashboard/conversations/{id}` devuelve `pending_draft` con subtotal/descuento/total y stock disponible neto.
  - Edición de carrito en `POST /dashboard/conversations/{id}/resolve` (`items`): modifica cantidades, elimina ítems, agrega SKU nuevo con precio fresco del catálogo, rechaza con `422` SKU inexistente o exceso de stock, descarta borrador si `items=[]`, y reenvía la propuesta actualizada al cliente para reconfirmación.
  - `_record_silenced_message` transcribe audio / lee imagen cuando el lector está habilitado (guardando el texto en el checkpointer sin binarios en disco) y cae a `[audio]` / `[imagen]` si el lector está apagado o falla.
  - Filtro de historial, cálculo de `waiting_minutes` / `is_expired` (> 24 h), indicador de mensajes del cliente durante el silencio y archivado de derivación vencida sin enviar mensaje.
  - `verificar_claves` reporta el estado de `OPERATOR_TELEGRAM_CHAT_ID`.

### Verificación manual
1. Derivar una conversación desde Telegram (*«pasame con un asesor, quiero descuento por bulto»*) y confirmar la alerta inmediata (sin PII) en el chat del operador.
2. Mandar un mensaje adicional mientras está silenciada y verificar en `/dashboard/ui` el badge de la pestaña *Conversaciones*, el indicador de mensaje nuevo, el badge de SLA, la preselección según motivo y la tarjeta de propuesta vigente con vista previa del descuento.
3. Resolver con 10 % de descuento y reactivar el bot; validar desde Telegram que el cliente recibe el mensaje y la propuesta actualizada.
4. Probar un producto del rubro no cargado (`a_consultar`) vs. uno `fuera_del_rubro` y confirmar que solo el primero dispara alerta informativa y que el bot sigue respondiendo en ambos casos.
