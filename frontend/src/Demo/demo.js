"use strict";
const $ = (id) => document.getElementById(id);
let active = false,
  deadline = 0,
  pending = null,
  sending = false;
const lifecycle =
  "BroadcastChannel" in window
    ? new BroadcastChannel("sales-demo-lifecycle")
    : null;
if (lifecycle)
  lifecycle.onmessage = (event) => {
    if (event.data === "ended")
      ended("La prueba se terminó desde otra pestaña.");
  };
const money = (value) =>
  new Intl.NumberFormat("es-AR", { style: "currency", currency: "ARS" }).format(
    Number(value),
  );
function notice(message = "") {
  $("notice").textContent = message;
  $("notice").hidden = !message;
}
function ended(message) {
  active = false;
  deadline = 0;
  pending = null;
  $("workspace").hidden = true;
  $("ended").hidden = false;
  $("session-info").textContent = "Prueba finalizada";
  if ($("messages")) $("messages").replaceChildren();
  if ($("message")) $("message").value = "";
  if ($("orders")) $("orders").replaceChildren();
  if ($("stock")) $("stock").replaceChildren();
  if ($("metrics")) $("metrics").replaceChildren();
  if (message) notice(message);
}
async function api(path, options = {}) {
  const response = await fetch("/demo/api" + path, {
    credentials: "same-origin",
    cache: "no-store",
    ...options,
  });
  const body = await response.json();
  if (!response.ok) {
    if (response.status === 410)
      ended("La prueba terminó o venció. Podés iniciar otra.");
    throw new Error(
      typeof body.detail === "string"
        ? body.detail
        : "No pudimos completar la operación.",
    );
  }
  return body;
}
function post(path, data = {}) {
  return api(path, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
}
function session(info) {
  deadline = info.expires_at * 1000;
  $("session-info").dataset.turns = String(info.remaining_turns);
  tick();
}
function tick() {
  if (!active || !deadline) return;
  const remaining = Math.max(0, Math.ceil((deadline - Date.now()) / 60000));
  $("session-info").textContent =
    `${remaining} min de sesión · ${$("session-info").dataset.turns} mensajes disponibles`;
  if (!remaining) ended("Tu sesión venció. Iniciá otra prueba para continuar.");
}
function bubble(content, role) {
  const box = document.createElement("div");
  box.className = "bubble " + role;
  const who = document.createElement("span");
  who.className = "who";
  who.textContent = role === "user" ? "VOS" : "ASISTENTE DE VENTAS";
  const text = document.createElement("span");
  text.textContent = content;
  box.append(who, text);
  $("messages").append(box);
  $("messages").scrollTop = $("messages").scrollHeight;
  return box;
}
async function dashboard() {
  const data = await api("/dashboard");
  if (!active) return;
  session(data.session);
  $("metrics").replaceChildren();
  for (const [value, label] of [
    [data.orders.filter((o) => o.own).length, "Tus pedidos"],
    [data.orders.filter((o) => !o.own).length, "Pedidos de ejemplo"],
    [data.summary.distinct_products_today, "Productos pedidos hoy"],
    [data.summary.low_stock_products_count, "Productos con stock bajo"],
  ]) {
    const item = document.createElement("div");
    item.className = "metric";
    const num = document.createElement("strong");
    num.textContent = String(value);
    const cap = document.createElement("span");
    cap.textContent = label;
    item.append(num, cap);
    $("metrics").append(item);
  }
  $("orders").replaceChildren();
  for (const order of data.orders) {
    const tr = document.createElement("tr");
    if (order.own) tr.className = "own";
    for (const value of [
      order.order_id,
      order.own ? "Tu pedido" : "Ejemplo",
      order.items_summary,
      order.status,
      money(order.total),
    ]) {
      const td = document.createElement("td");
      td.textContent = value;
      tr.append(td);
    }
    $("orders").append(tr);
  }
  $("stock").replaceChildren();
  for (const product of data.stock) {
    const tr = document.createElement("tr");
    for (const value of [
      product.name + " " + (product.presentation || ""),
      String(product.stock),
      money(product.price),
    ]) {
      const td = document.createElement("td");
      td.textContent = value;
      tr.append(td);
    }
    $("stock").append(tr);
  }
}
async function boot() {
  try {
    notice();
    const info = await post("/session");
    active = true;
    $("workspace").hidden = false;
    $("ended").hidden = true;
    session(info);
    if (document.body.dataset.page === "chat") {
      const history = await api("/messages");
      if (!active) return;
      $("messages").replaceChildren();
      if (!history.length)
        bubble(
          "¡Hola! ¿Qué te preparo hoy? Podés pedir productos del catálogo de ejemplo.",
          "bot",
        );
      for (const row of history) {
        bubble(row.content, "user");
        bubble(row.reply, "bot");
      }
      $("send").disabled = false;
    } else await dashboard();
  } catch (error) {
    notice(error.message);
  }
}
if ($("chat-form")) {
  $("chat-form").addEventListener("submit", async (event) => {
    event.preventDefault();
    if (!active || sending) return;
    const text = $("message").value.trim();
    if (!text) return;
    if (!pending || pending.text !== text)
      pending = { request_id: crypto.randomUUID(), text };
    sending = true;
    $("send").disabled = true;
    $("send").textContent = "Respondiendo…";
    notice();
    try {
      const result = await post("/messages", pending);
      if (!active) return;
      bubble(text, "user");
      bubble(result.reply, "bot");
      $("message").value = "";
      pending = null;
      session(result.session);
    } catch (error) {
      notice(error.message + " El texto queda listo para reintentar.");
    } finally {
      sending = false;
      $("send").disabled = !active;
      $("send").textContent = "Enviar →";
      if (active) $("message").focus();
    }
  });
  $("message").addEventListener("keydown", (event) => {
    if (event.key === "Enter" && !event.shiftKey && !event.isComposing) {
      event.preventDefault();
      $("chat-form").requestSubmit();
    }
  });
}
$("end").addEventListener("click", async () => {
  if (!active) return;
  if (
    !window.confirm(
      "¿Terminar la prueba y eliminar tus pedidos y conversación?",
    )
  )
    return;
  try {
    await post("/end");
    lifecycle?.postMessage("ended");
    ended();
    notice();
  } catch (error) {
    notice(error.message);
  }
});
$("restart").addEventListener("click", () => boot());
if ($("refresh"))
  $("refresh").addEventListener("click", () =>
    dashboard().catch((error) => notice(error.message)),
  );
window.addEventListener("pageshow", (event) => {
  if (event.persisted) location.reload();
});
setInterval(tick, 15000);
boot();
