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
    page = page.replace(
        "family=Inter:wght@400;500;600;700&display=swap",
        "family=Inter+Tight:wght@400;500;600;700&family=Inter:wght@400;500;600;700"
        "&family=IBM+Plex+Mono:wght@400;500&display=swap",
    )
    page = re.sub(r' style="[^\"]*"', "", page)
    page = page.replace("Dashboard Operativo", "Dashboard de tu prueba")
    page = page.replace(">Operativo</span>", ">Tu sesión privada</span>")
    # Reutiliza el HTML real del chat: misma marca, navegación y estado de sesión.
    chat = (FRONTEND / "Demo/chat.html").read_text()
    shared_header = re.search(
        r'(<header class="top">.*?</header>.*?<div class="session-bar">.*?</div>)', chat, flags=re.S
    ).group(1)
    shared_header = shared_header.replace('id="end"', 'id="personal-end"')
    shared_header = shared_header.replace('id="session-info"', 'id="personal-session-info"')
    header = re.search(r"<header\b[^>]*>.*?</header>", page, flags=re.S).group(0)
    controls = re.search(r"<!-- Controls -->\s*(.*?)\s*</div>\s*</header>", header, flags=re.S).group(1)
    replacement = (
        '<div class="personal-demo-shell">' + shared_header + "</div>"
        '<section class="personal-dashboard-toolbar" aria-label="Controles del dashboard">'
        "<span>Pedidos de ejemplo y los tuyos · Stock y métricas</span>" + controls + "</section>"
    )
    page = page.replace(header, replacement, 1)
    page = page.replace(
        "</main>",
        '</main><p class="personal-demo-integration">'
        "Integrable con WhatsApp, Telegram y otros servicios de mensajería.</p>",
        1,
    )
    page = page.replace('onclick="', 'data-demo-click="').replace('onchange="', 'data-demo-change="')
    return {
        "page": page,
        "dashboard-app.js": app,
        "dashboard-theme.js": scripts[1],
        "dashboard-style.css": style
        + """
body {background: #fafaf8 url('/demo/assets/cosmetica-background.jpg') center top / cover fixed;}
.personal-demo-shell {max-width:1440px;margin:0 auto;padding:28px 32px 0;width:100%;
  background:rgba(250,250,248,.70);color:#121212;}
.personal-demo-shell .top {display:flex;justify-content:space-between;align-items:center;gap:20px;
  border-bottom:1px solid #121212;padding-bottom:20px;}
.personal-demo-shell .brand {font:700 23px "Inter Tight",Inter,system-ui,sans-serif;
  text-decoration:none;letter-spacing:-.8px;}
.personal-demo-shell .brand span {display:block;font:11px "IBM Plex Mono",monospace;
  letter-spacing:1px;margin-top:3px;}
.personal-demo-shell nav {display:flex;align-items:center;gap:22px;font-size:14px;}
.personal-demo-shell nav a {text-decoration:none;}
.personal-demo-shell button {border:1px solid currentColor;border-radius:5px;padding:12px 18px;
  font:600 15px Inter,system-ui,sans-serif;background:transparent;cursor:pointer;}
.personal-demo-shell a:focus-visible, .personal-demo-shell button:focus-visible {
  outline:3px solid #587344;outline-offset:4px;}
.personal-demo-shell .session-bar {display:flex;justify-content:space-between;align-items:center;
  gap:15px;margin:22px 0;}
.personal-demo-shell .badge {display:inline-block;background:#dcebd4;color:#121212;
  padding:7px 10px;font:12px "IBM Plex Mono",monospace;letter-spacing:.8px;}
#personal-session-info {font-size:13px;color:#6e6e6a;}
.personal-dashboard-toolbar {max-width:1440px;width:100%;margin:0 auto;padding:12px 32px;
  display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;
  background:rgba(250,250,248,.94);border-bottom:1px solid #e2e2dc;}
.personal-dashboard-toolbar > span {font-size:13px;color:#6e6e6a;}
.personal-demo-integration {max-width:1440px;width:100%;margin:0 auto;padding:20px 32px;font-size:12px;color:#6e6e6a;}
body > main {background:rgba(250,250,248,.88);}
.dark body > main, .dark .personal-dashboard-toolbar, .dark .personal-demo-shell {
  background:rgba(9,9,11,.94);color:#f4f4f5;}
.dark .personal-demo-shell .top {border-color:#d4d4d8;}
@media (max-width:740px) {
  .personal-demo-shell {padding:20px 20px 0;}
  .personal-demo-shell .top {align-items:flex-start;flex-direction:column;gap:15px;}
  .personal-demo-shell nav {gap:14px;flex-wrap:wrap;}
  .personal-demo-shell .brand {font-size:21px;}
  .personal-demo-shell .session-bar {align-items:flex-start;flex-direction:column;gap:8px;}
  .personal-dashboard-toolbar {padding:12px 20px;}
  .personal-demo-integration {padding:16px 20px;}
}
#btnAuthModal, #devToolsBar, .personal-unavailable {display:none !important;}
""",
    }
