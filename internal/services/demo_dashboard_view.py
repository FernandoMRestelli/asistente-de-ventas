"""Adaptación de la plantilla operativa: una sola interfaz y assets de demo bajo CSP estricta."""

import re
from functools import lru_cache
from pathlib import Path

FRONTEND = Path(__file__).resolve().parents[2] / "frontend/src"


@lru_cache(maxsize=1)
def resources() -> dict[str, str]:
    source = (FRONTEND / "Dashboard/index.html").read_text()
    scripts = re.findall(r"<script>(.*?)</script>", source, flags=re.S)
    style = re.search(r"<style>(.*?)</style>", source, flags=re.S).group(1)
    app = scripts[-1]
    # El dashboard público nunca lee ni envía la credencial del operador.
    first, last = app.index("    function getToken()"), app.index("    function showToast(")
    app = app[:first] + "    function getToken() { return ''; }\n    function setToken() {}\n" + app[last:]
    first, last = app.index("    async function apiFetch("), app.index("    function buildActionButtons(")
    app = app[:first] + "    const apiFetch = personalDashboardFetch;\n" + app[last:]
    app = app[: app.index("    const currentToken = getToken();")] + "    startPersonalDashboard();\n"
    app = app.replace('style="background-color:', 'data-swatch="')
    app = app.replace("let autoRefreshActive = true;", "let autoRefreshActive = false;")
    app = app.replace('onclick="', 'data-demo-click="').replace('onchange="', 'data-demo-change="')
    page = re.sub(r"<script\b[^>]*>.*?</script>", "", source, flags=re.S)
    page = re.sub(r"<style>.*?</style>", "", page, flags=re.S)
    page = page.replace(
        "</head>",
        """
      <link rel="stylesheet" href="/demo/assets/dashboard-utilities.css">
      <link rel="stylesheet" href="/demo/assets/dashboard-style.css">
      <script src="/demo/assets/dashboard-theme.js"></script>
      <script src="/demo/assets/chart-4.4.3.min.js" defer></script>
      <script src="/demo/assets/dashboard-personal.js" defer></script>
      <script src="/demo/assets/dashboard-app.js" defer></script>
    </head>""",
    )
    page = re.sub(r' style="[^\"]*"', "", page)
    page = page.replace("Dashboard Operativo", "Dashboard de tu prueba")
    page = page.replace(">Operativo</span>", ">Tu sesión privada</span>")
    nav = """<nav class="personal-demo-nav" aria-label="Navegación de la prueba">
      <a href="/demo">Asistente de ventas</a><a href="/demo/chat">Chat</a>
      <a href="/demo/dashboard">Mi dashboard</a><a href="/demo/traces">Seguimiento MLFlow</a>
      <span id="personal-session-info" role="status">Preparando tu prueba…</span>
      <button type="button" id="personal-end">Terminar prueba</button>
      </nav><p class="personal-demo-note">Datos ficticios · Solo tu sesión.
      Incluye pedidos de ejemplo y los que confirmes en el chat.
      Podés simular estados sin afectar otros visitantes.
      Integrable con WhatsApp, Telegram y otros servicios de mensajería.</p>"""
    page = re.sub(r"(<body[^>]*>)", r"\1" + nav, page, count=1)
    page = page.replace('onclick="', 'data-demo-click="').replace('onchange="', 'data-demo-change="')
    return {
        "page": page,
        "dashboard-app.js": app,
        "dashboard-theme.js": scripts[1],
        "dashboard-style.css": style
        + """
body {background: #fafaf8 url('/demo/assets/cosmetica-background.jpg') center top / cover fixed;}
body > header {top: 0;}
.personal-demo-nav {display:flex;flex-wrap:wrap;gap:16px;align-items:center;
  padding:16px 24px;background:rgba(250,250,248,.96);font-size:14px;}
.personal-demo-nav a {text-decoration:underline;text-underline-offset:4px;}
.personal-demo-nav button {margin-left:auto;border:1px solid #6c5b80;border-radius:6px;padding:6px 12px;}
.personal-demo-note {padding:10px 24px;background:rgba(250,250,248,.96);font-size:12px;}
body > main {background:rgba(250,250,248,.88);}
.dark body > main, .dark .personal-demo-nav, .dark .personal-demo-note {background:rgba(9,9,11,.94);}
#btnAuthModal, #devToolsBar, .personal-unavailable {display:none !important;}
""",
    }
