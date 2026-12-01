# Mejoras

Lo que falta para cerrar el MVP. **No se suman funcionalidades nuevas:** solo se corrige, se mide y se despliega
lo que ya existe. Se actualiza al cerrar cada PR que cambie esta lista. Para retomar: «leé MEJORAS.md y seguimos con
el punto X». El historial de mediciones anteriores está en el historial de git de este archivo.

## Estado

- **Agente:** cuatro skills (`tomar_pedido`, `confirmar_pedido`, `informar` y `derivar_o_cancelar`), pedidos por texto,
  foto y audio en Telegram, propuesta que el cliente confirma o corrige, derivación a una persona y consulta de estado.
  La aceptación, los productos, las cantidades, los precios y las medidas se controlan en código antes de registrar.
- **Datos:** catálogo y pedidos en Google Sheets o CSV, dashboard operativo con token de operador.
- **Medición:** `evaluar_agente` (sets `pedidos`, `mensajes` y `adversariales`, con grupo reservado),
  `evaluar_busqueda` (sin LLM, con piso en el CI) y trazas en MLflow.
- **Última medición (2026-12-01, los 3 sets × 3 repeticiones = 336 corridas, `gpt-6-luna`, `docs/benchmark-agente/README.md`):**
  93,2 % de aciertos globales y 0 registros indebidos (US$ 0,73 total): `pedidos` 93,1 % (dev 97,0 % / res 89,7 %, recall 98,9 %, precisión 99,8 %), `mensajes` 94,0 % (dev 90,6 % / res 100,0 %) y `adversariales` 92,1 % (dev 94,7 % / res 89,5 %). En `pedidos`/`reservado` siguen las 6 líneas perdidas de «termoprotector» (punto 1).

## Qué falta para el MVP

En orden. Cada punto es una PR o una decisión del equipo.

1. **Pasar el umbral de release (RNF-15) en el reservado.**
   - «termoprotector», en una palabra, no encuentra el protector térmico, y el agente lo deja «para consultar». Se
     arregla en la búsqueda y, como salió de un caso reservado, se regeneran los reservados con otra semilla (D-50).
   - La búsqueda tolerante toma «tijera» por «ligera» y ofrece una máscara (parecido 0,83 con dos letras cambiadas).
     No manda nada sin preguntar, pero ofrece un producto que no tiene nada que ver: hay que endurecer el parecido
     entre palabras cortas sin perder los errores de tipeo que hoy se encuentran (CA-63, CA-64).
2. **Re-medir `pedidos` tras el punto 1** (la línea de base completa de los tres sets ya quedó medida el 2026-12-01 en
   [`docs/benchmark-agente/README.md`](docs/benchmark-agente/README.md), con D-21 tomada en `gpt-6-luna`, D-28 confirmada en los umbrales de RNF-15 y D-51 medida en p50 2 / p95 4 / máx. 7 iteraciones). Solo falta volver a correr `pedidos` una vez resuelto el punto 1 para verificar el gate RNF-15 en verde.
3. **Decidir si WhatsApp entra en el MVP.** El [roadmap](docs/roadmap.md) lo pide en «¿Cuándo está listo el MVP?» («el flujo
   se puede ejecutar desde WhatsApp»), pero el webhook solo valida la firma y no procesa mensajes: hacerlo es una
   funcionalidad nueva. Si el canal del MVP es Telegram, hay que corregir el roadmap.
4. **Probar contra las planillas reales:** `python -m internal.verificar_claves` y un pedido de punta a punta que
   aparezca en Sheet 2 y en el dashboard. La medición del 2026-11-29 se hizo con los CSV.
5. **Desplegar:** hoy cada integrante corre producción en el Docker de su máquina (D-03). Falta un servidor siempre
   prendido para el bot compartido, y la release del MVP con su changelog.
6. **Decidir la ventana para agrupar mensajes seguidos (D-26):** está implementada y apagada
   (`MESSAGE_GROUP_SECONDS=0`). Prenderla suma esa espera a cada respuesta.

## Decisiones cerradas

- **El orquestador con sub-loops no se queda (D-36, 2026-11-29).** Con el mismo código, prompt y casos, hizo un 11 % más de llamadas que el
  loop único (2,57 contra 2,32 por caso), el sub-loop usó el 81 % de los tokens por llamada del loop (el umbral de
  RNF-17 era el 50 %), dio los mismos aciertos y subió el p95 de 18 s a 31 s. Ahorra llamadas en las listas claras
  y gasta de 2 a 3 veces más cuando hay dudas o correcciones. Queda en el código detrás de `AGENT_ORQUESTADOR`, apagado; la precarga
  y el contexto del cliente siguen. Detalle en la [spec](docs/spec/orquestador-y-sub-loops.md).

## Limitaciones aceptadas para el MVP

- El stock sale de una planilla: se revalida al confirmar, pero Google Sheets no permite reservarlo. Las órdenes
  activas en SQLite descuentan unidades para no vender dos veces lo mismo.
- SQLite en `data/` alcanza con una sola instancia; dos procesos escribiendo a la vez no.
- El control de la aceptación no cubre todo (D-47, D-49): después de una respuesta informativa sin opciones, un
  «dale» lo decide el modelo.
- La cancelación de una orden la hace el operador (`POST /orders/{order_id}/cancel`), no el cliente por chat.
- En MLflow el span `pausa` figura con error en todos los turnos: es el `Interrupt` con el que LangGraph manda la
  respuesta, no una falla.

## Fuera del MVP

Chat web (`POST /chat/messages` devuelve `501`), embeddings para las búsquedas por necesidad (D-29), sub-loops en
paralelo (D-35), umbrales del sensor de calidad con uso real (D-52) y lo que el [roadmap](docs/roadmap.md) deja para
la v2.
