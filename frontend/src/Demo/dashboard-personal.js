/* Adaptador del dashboard operativo a una sesión anónima. Nunca usa tokens de operador. */
"use strict";
let personalDeadline = 0;
let personalEnded = false;
const personalLifecycle =
  "BroadcastChannel" in window
    ? new BroadcastChannel("sales-demo-lifecycle")
    : null;
if (personalLifecycle)
  personalLifecycle.onmessage = (event) => {
    if (event.data === "ended") closePersonalDashboard();
  };
function closePersonalDashboard() {
  if (personalEnded) return;
  personalEnded = true;
  document.body.replaceChildren();
  location.replace("/demo");
}
function showPersonalDeadline() {
  if (personalEnded || !personalDeadline) return;
  const minutes = Math.max(
    0,
    Math.ceil((personalDeadline - Date.now()) / 60000),
  );
  const field = document.getElementById("personal-session-info");
  if (field)
    field.textContent = `${minutes} min de sesión · Solo tus datos y ejemplos`;
  if (!minutes) closePersonalDashboard();
}
async function personalDashboardFetch(url, options = {}) {
  const method = (options.method || "GET").toUpperCase();
  let path;
  if (
    method === "GET" &&
    /^\/dashboard\/(summary|orders|stock|metrics|conversations(?:\/\d+)?|demo\/status)(?:\?|$)/.test(
      url,
    )
  ) {
    path = url.replace("/dashboard/", "/demo/api/operational/");
  } else if (method === "GET" && url === "/orders/export") {
    path = "/demo/api/operational/orders/export";
  } else if (method === "POST" && /^\/orders\/ORD-\d+\/status$/.test(url)) {
    path = "/demo/api/operational" + url;
  } else {
    throw new Error(
      "Esta acción administrativa no está disponible en la demo personal.",
    );
  }
  const response = await fetch(path, {
    method,
    body: options.body,
    headers: { "Content-Type": "application/json" },
    credentials: "same-origin",
    cache: "no-store",
  });
  if (response.status === 410) {
    closePersonalDashboard();
    throw new Error("La prueba terminó o venció.");
  }
  if (personalEnded) throw new Error("La prueba terminó.");
  const expires = Number(response.headers.get("X-Demo-Expires-At"));
  if (expires) {
    personalDeadline = expires * 1000;
    showPersonalDeadline();
  }
  return response;
}
async function startPersonalDashboard() {
  document.getElementById("btnAuthModal").classList.add("hidden");
  for (const node of [
    document.getElementById("convScenario").closest(".bg-zinc-50"),
    document.getElementById("convCartSection"),
    document.getElementById("btnArchiveExpired"),
  ]) {
    node.classList.add("personal-unavailable");
  }
  const toggle = document.getElementById("toggleAutoRefresh");
  toggle.disabled = true;
  toggle.title =
    "Actualizá manualmente: la prueba no se mantiene activa en segundo plano";
  document.getElementById("countdownText").textContent = "Manual";
  toggle.querySelector("span").className = "w-2 h-2 rounded-full bg-zinc-400";
  document.getElementById("personal-end").onclick = async () => {
    if (!confirm("¿Terminar la prueba y eliminar tus pedidos y conversación?"))
      return;
    const response = await fetch("/demo/api/end", {
      method: "POST",
      credentials: "same-origin",
      headers: { "Content-Type": "application/json" },
      body: "{}",
    });
    if (response.ok) {
      personalLifecycle?.postMessage("ended");
      closePersonalDashboard();
    } else
      showToast("No pudimos terminar la prueba. Volvé a intentar.", "error");
  };
  try {
    const response = await fetch("/demo/api/session", {
      method: "POST",
      credentials: "same-origin",
      headers: { "Content-Type": "application/json" },
      body: "{}",
    });
    if (!response.ok)
      throw new Error(
        "No pudimos iniciar la prueba. Volvé a la portada e intentá de nuevo.",
      );
    personalDeadline = (await response.json()).expires_at * 1000;
    showPersonalDeadline();
    await refreshAll();
  } catch (error) {
    showToast(error.message, "error");
  }
}
// Reemplaza atributos inline por una lista cerrada de acciones; sin eval ni Function.
document.addEventListener("click", (event) => {
  const target = event.target.closest("[data-demo-click]");
  if (!target || personalEnded) return;
  const action = target.dataset.demoClick;
  let match;
  if ((match = action.match(/^openOrderDetail\('(ORD-\d+)'\)$/))) {
    openOrderDetail(match[1]);
  } else if (
    (match = action.match(
      /^event\.stopPropagation\(\);\s*requestStatusChange\('(ORD-\d+)', '(Preparado|Despachado|Retirado|Entregado|Cancelado)'\)$/,
    ))
  ) {
    event.stopPropagation();
    requestStatusChange(match[1], match[2]);
  } else if ((match = action.match(/^openConversationModal\((\d+)\)$/))) {
    openConversationModal(Number(match[1]));
  }
});
window.addEventListener("pageshow", (event) => {
  if (event.persisted) location.reload();
});
setInterval(showPersonalDeadline, 15000);

// Las leyendas dinámicas usan propiedades CSS, sin atributos style inline en el HTML generado.
new MutationObserver(() => {
  for (const node of document.querySelectorAll("[data-swatch]")) {
    if (/^#[0-9a-f]{6}$/i.test(node.dataset.swatch.trim()))
      node.style.backgroundColor = node.dataset.swatch.trim();
  }
}).observe(document.body, { childList: true, subtree: true });
