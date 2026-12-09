# Dashboard operativo en la demo personal

| RF | Requisito |
|---|---|
| RF-206 | `/demo/dashboard` reutiliza la interfaz del dashboard operativo: pedidos con detalle y filtros, resumen por período, ventas/KPIs con gráficos y desglose, catálogo/stock completo, derivaciones de la sesión en solo lectura y descarga Excel. Comparte el encabezado de marca, navegación, Terminar prueba y barra de sesión del chat y las trazas. Los controles operativos quedan en una barra secundaria, sin repetir la marca. Conserva el fondo de perfumería. No pide token de operador. |
| RF-207 | Todos los datos y acciones se ejecutan dentro del sandbox de la cookie, mediante rutas explícitas `/demo/api/operational/*`. Incluye los 20 pedidos ficticios iniciales y los confirmados por ese visitante. Las etiquetas distinguen «Tu pedido» de «Cliente de ejemplo» sin exponer el identificador interno de sesión. No acepta un selector de cliente/base. Consultas, Excel y cambios de estado no acceden a datos operativos, Google Sheets o Telegram. |
| RF-208 | El visitante puede simular cambios de estado solo de órdenes ya existentes en su sandbox, respetando las transiciones del negocio. No se publica crear/confirmar órdenes, resolver derivaciones, resetear datos ni activar/desactivar el modo demo global. El panel muestra las derivaciones en solo lectura. Las credenciales y endpoints operativos originales conservan su protección. |
| RF-209 | Las rutas requieren sesión vigente; mutaciones también exigen mismo origen y JSON. La recarga automática comienza pausada y las pestañas abiertas no mantienen la prueba viva sin interacción. Vencimiento o Terminar prueba elimina/oculta datos y comunica el cierre a las otras pestañas. Reutiliza la plantilla operativa con assets locales, sin iframe, token localStorage, scripts inline/eval o relajación global de CSP. |

Las métricas son las del sandbox, no cifras del negocio real. El stock inicial es ficticio; los ejemplos no reservan stock. Se preserva la cantidad de ejemplos de las sesiones existentes; la semilla de sesiones nuevas agrega marca/categoría a las líneas para los gráficos. No necesita un servidor MLflow externo ni nuevas claves.

La interfaz operativa mantiene una sola plantilla (`frontend/src/Dashboard/index.html`); un adaptador la sirve bajo `/demo` con datos aislados, scripts y CSS externos locales. Tailwind 3.4.17 se compila solo al desarrollar, sin compilador/CDN en el navegador. Chart.js 4.4.3 se distribuye localmente con licencia MIT. Si se cambia la plantilla, regenerar el CSS con el comando documentado.

| CA | Criterio |
|---|---|
| CA-341 | Dos cookies reciben los mismos ejemplos, pero pedido/nota única confirmada en A solo aparece en tablas, detalle, KPIs y Excel de A. La base operativa permanece intacta y las integraciones externas no se llaman. |
| CA-342 | Cambiar estado modifica solo el sandbox correspondiente y valida transiciones. Sin cookie/vencida es 410; otro origen es 403. Rutas de reset, activación global y resolución humana no existen en la API pública. |
| CA-343 | La página reutiliza el dashboard operativo con tabs, gráficos, búsqueda/detalle y exportación; muestra nombres de ejemplo y «Tu pedido», navegación privada y cierre. No solicita/lee/envía credencial de operador, no carga scripts remotos ni requiere unsafe-inline/eval. |
| CA-344 | Cierre/vencimiento limpia UI y otras pestañas; la recarga automática inicia pausada. Filtrar/cambiar estado/exportar conserva los límites de la sesión y no llama al LLM. |
