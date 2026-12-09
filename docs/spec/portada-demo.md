# Portada de la demo personal

| ID | Requisito |
|---|---|
| RF-194 | `/demo` y `/demo/` muestran una portada pública con la identidad Asistente de ventas y el estilo de la presentación v6: blanco cálido, tinta negra, verde suave, Inter/Inter Tight e IBM Plex Mono, íconos lineales y tarjetas. |
| RF-195 | Tres accesos: Conversar con el Asistente de ventas (`/demo/chat`), Ver mi dashboard (`/demo/dashboard`) y Cómo funciona (sección local). No se abre Telegram ni se crea una sesión ni se llama al LLM al mirar la portada. |
| RF-196 | El flujo muestra mensaje → interpretación → catálogo → propuesta → confirmación → pedido registrado. La confirmación es explícita y el registro temporal corresponde solo al visitante. Se explican vencimiento, datos ficticios e integraciones; diseño adaptable al celular y navegación accesible. |

La URL compartible es `https://<servicio>/demo`. No se cambia la raíz `/` del PR #155 ni se
quita autenticación a los endpoints operativos. La portada necesita el chat y el backend de
sesiones; el botón de trazabilidad personal se agrega en otro PR.

| CA | Verificación |
|---|---|
| CA-328 | La portada devuelve HTML con los tres destinos correctos y sin enlace a Telegram. |
| CA-329 | Abrir portada y CSS no crea cookies ni sesión, y funciona sin credenciales de operador o LLM. Apagada la demo, devuelve 404. |
| CA-330 | Se explica confirmación, aislamiento, datos ficticios e integraciones. Los assets respetan CSP y el diseño incluye adaptación móvil. |

Pruebas: `tests/test_demo_landing.py` y comprobación de navegador en escritorio y móvil.
