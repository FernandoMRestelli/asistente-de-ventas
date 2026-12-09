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
let catalogProducts = [];
let selectedAttachment = null,
  previewUrl = null,
  recorder = null,
  recordingStream = null,
  recordingTimer = null,
  mediaCaps = null,
  recordingStarting = false;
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
  clearMedia();
  stopRecording(true);
  $("workspace").hidden = true;
  $("ended").hidden = false;
  $("session-info").textContent = "Prueba finalizada";
  if ($("messages")) $("messages").replaceChildren();
  if ($("message")) $("message").value = "";
  if ($("orders")) $("orders").replaceChildren();
  if ($("stock")) $("stock").replaceChildren();
  if ($("metrics")) $("metrics").replaceChildren();
  if ($("traces")) $("traces").replaceChildren();
  if ($("usage-note")) $("usage-note").textContent = "";
  catalogProducts = [];
  if ($("catalog-products")) $("catalog-products").replaceChildren();
  if ($("catalog-search")) $("catalog-search").value = "";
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
      await loadCapabilities();
      await loadCatalog();
    } else if (document.body.dataset.page === "traces") await traceDashboard();
    else await dashboard();
  } catch (error) {
    notice(error.message);
  }
}
if ($("chat-form")) {
  $("chat-form").addEventListener("submit", async (event) => {
    event.preventDefault();
    if (!active || sending || recorder || recordingStarting) return;
    const text = $("message").value.trim();
    if (!text && !selectedAttachment) return;
    if (
      !pending ||
      pending.text !== text ||
      pending.attachment !== selectedAttachment
    )
      pending = {
        request_id: crypto.randomUUID(),
        text,
        attachment: selectedAttachment,
      };
    sending = true;
    mediaControls();
    $("message").disabled = true;
    $("send").disabled = true;
    $("send").textContent = "Respondiendo…";
    notice();
    try {
      let result;
      if (pending.attachment) {
        const { file, kind } = pending.attachment;
        if (!pending.payload)
          pending.payload = {
            request_id: pending.request_id,
            caption: text,
            kind,
            mime: file.type.split(";")[0],
            data: await encodeFile(file),
          };
        result = await post("/attachments", pending.payload);
      } else
        result = await post("/messages", {
          request_id: pending.request_id,
          text,
        });
      if (!active) return;
      const label = pending.attachment
        ? (pending.attachment.kind === "audio"
            ? "[Audio enviado]"
            : "[Imagen enviada]") + (text ? "\n" + text : "")
        : text;
      bubble(label, "user");
      bubble(result.reply, "bot");
      $("message").value = "";
      pending = null;
      clearMedia();
      session(result.session);
      loadCatalog();
    } catch (error) {
      notice(
        error.message +
          " El mensaje y el adjunto quedan listos para reintentar.",
      );
    } finally {
      sending = false;
      $("message").disabled = false;
      mediaControls();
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
    (document.body.dataset.page === "traces"
      ? traceDashboard()
      : dashboard()
    ).catch((error) => notice(error.message)),
  );
window.addEventListener("pageshow", (event) => {
  if (event.persisted) location.reload();
});
setInterval(tick, 15000);
boot();

async function traceDashboard() {
  const data = await api("/traces");
  if (!active) return;
  session(data.session);
  const rows = data.traces;
  const incomplete = rows.some((row) => !row.usage_complete);
  const input = rows.reduce((n, row) => n + (row.input_tokens ?? 0), 0);
  const output = rows.reduce((n, row) => n + (row.output_tokens ?? 0), 0);
  const calls = rows.reduce((n, row) => n + row.llm_calls, 0);
  $("metrics").replaceChildren();
  for (const [value, label] of [
    [rows.length, "Turnos"],
    [calls, "Llamadas al modelo"],
    [input, "Tokens del agente · entrada" + (incomplete ? " · parcial" : "")],
    [output, "Tokens del agente · salida" + (incomplete ? " · parcial" : "")],
  ]) {
    const box = document.createElement("div");
    box.className = "metric";
    const num = document.createElement("strong");
    num.textContent = String(value);
    const cap = document.createElement("span");
    cap.textContent = label;
    box.append(num, cap);
    $("metrics").append(box);
  }
  $("usage-note").textContent = incomplete
    ? "Hay llamadas sin uso completo reportado por el proveedor. Los totales son parciales; no significan consumo cero."
    : "Tokens del agente reportados por el proveedor. El audio y la visión se muestran por separado en cada recorrido; no se estima un costo monetario.";
  $("empty-traces").hidden = rows.length > 0;
  $("traces").replaceChildren();
  rows.forEach((row, index) => {
    const tr = document.createElement("tr");
    for (const value of [
      String(index + 1),
      String(row.llm_calls),
      row.input_tokens === null ? "No informado" : String(row.input_tokens),
      row.output_tokens === null ? "No informado" : String(row.output_tokens),
      (row.latency_ms / 1000).toFixed(2) + " s",
    ]) {
      const td = document.createElement("td");
      td.textContent = value;
      tr.append(td);
    }
    const td = document.createElement("td");
    const details = document.createElement("details");
    details.className = "trace-detail";
    const summary = document.createElement("summary");
    summary.textContent =
      row.via === "confirmar_directo"
        ? "Confirmación sin modelo"
        : "Ver recorrido";
    details.append(summary);
    for (const line of [
      "Modelo: " +
        (row.llm_calls ? row.model || "No informado" : "Sin llamada al modelo"),
      "Proveedor: " + (row.provider || "—"),
      "Herramientas: " + (row.tools.join(" → ") || "Sin herramientas"),
      "Skills: " + (row.skills.join(", ") || "—"),
      "Errores: " + (row.errors.join(", ") || "Sin errores"),
      "Resultado: " + row.kind,
    ]) {
      const text = document.createElement("p");
      text.textContent = line;
      details.append(text);
    }
    if (row.media) {
      const media = row.media;
      const p = document.createElement("p");
      p.textContent =
        (media.kind === "audio" ? "Audio" : "Imagen") +
        ": " +
        media.provider +
        " / " +
        media.model +
        " · " +
        media.status +
        " · " +
        (media.kind === "audio"
          ? media.audio_seconds + " s (transcripción)"
          : "tokens de visión: " +
            (media.input_tokens ?? "No informado") +
            " entrada / " +
            (media.output_tokens ?? "No informado") +
            " salida");
      details.append(p);
    }
    td.append(details);
    tr.append(td);
    $("traces").append(tr);
  });
}

function catalogLabel(product) {
  const name = product.name;
  const compact = (value) => value.toLocaleLowerCase().replace(/\s+/g, "");
  return product.presentation &&
    !compact(name).includes(compact(product.presentation))
    ? name + " · " + product.presentation
    : name;
}
function renderCatalog() {
  if (!active || !$("catalog-products")) return;
  const clean = (value) =>
    value
      .toLocaleLowerCase()
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "");
  const query = clean($("catalog-search").value.trim());
  let matches = catalogProducts.filter((p) =>
    clean([p.name, p.brand || "", p.presentation || ""].join(" ")).includes(
      query,
    ),
  );
  matches.sort((a, b) => Number(b.stock > 0) - Number(a.stock > 0));
  let shown;
  if (!query) {
    const groups = new Map();
    for (const product of matches.filter((p) => p.stock > 0)) {
      const key = product.brand || "Otros";
      if (!groups.has(key)) groups.set(key, []);
      groups.get(key).push(product);
    }
    shown = [];
    while (
      shown.length < 12 &&
      [...groups.values()].some((group) => group.length)
    ) {
      for (const group of groups.values()) {
        if (group.length && shown.length < 12) shown.push(group.shift());
      }
    }
  } else shown = matches.slice(0, 12);
  $("catalog-products").replaceChildren();
  $("catalog-status").textContent = shown.length
    ? `Mostrando ${shown.length} de ${matches.length} productos · Precios de ejemplo`
    : "No hay productos para esta búsqueda. Probá otro nombre o marca.";
  for (const product of shown) {
    const item = document.createElement("li");
    item.className = "catalog-product";
    const text = document.createElement("div");
    const name = document.createElement("strong");
    name.textContent = catalogLabel(product);
    const price = document.createElement("small");
    price.textContent =
      money(product.price) +
      " · " +
      (product.stock > 0 ? product.stock + " disponibles" : "Sin stock");
    text.append(name, price);
    const button = document.createElement("button");
    button.type = "button";
    button.className = "quiet";
    button.textContent = "Usar producto +";
    button.disabled = product.stock <= 0;
    button.setAttribute("aria-label", "Usar " + catalogLabel(product));
    button.addEventListener("click", () => {
      if (!active || sending) return;
      const draft = $("message").value;
      const addition =
        (draft.trim() ? "\n1 " : "Quiero 1 ") + catalogLabel(product);
      if ((draft + addition).length > 4000) {
        notice(
          "El mensaje llegó al largo máximo. Enviá o acortá el texto antes de sumar productos.",
        );
        return;
      }
      $("message").value = draft + addition;
      $("message").focus();
      notice();
    });
    item.append(text, button);
    $("catalog-products").append(item);
  }
}
async function loadCatalog() {
  if (!$("catalog-products") || !active) return;
  try {
    const products = await api("/catalog");
    if (!active) return;
    catalogProducts = products;
    renderCatalog();
  } catch (error) {
    if (active)
      $("catalog-status").textContent =
        "No pudimos cargar el catálogo. Podés seguir escribiendo tu pedido o volver a abrir el chat.";
  }
}
if ($("catalog-search"))
  $("catalog-search").addEventListener("input", renderCatalog);

function mediaControls() {
  if (!$("image-file")) return;
  const locked = !active || sending || !!recorder || recordingStarting;
  $("image-file").disabled = locked || !mediaCaps?.image;
  $("audio-file").disabled = locked || !mediaCaps?.audio;
  $("remove-attachment").disabled = locked;
  $("send").disabled = locked;
  $("record").disabled =
    !active ||
    sending ||
    recordingStarting ||
    !mediaCaps?.audio ||
    !window.MediaRecorder ||
    !navigator.mediaDevices?.getUserMedia;
}
async function loadCapabilities() {
  mediaCaps = await api("/capabilities");
  if (!active) return;
  $("media-info").textContent =
    "Un archivo por mensaje · Imagen: 5 MB / 12 MP · Audio: 2 MB / 60 s. " +
    (!mediaCaps.audio ? "Audio no configurado. " : "") +
    (!mediaCaps.image ? "Imágenes no configuradas. " : "") +
    "Los adjuntos usan los modelos del servidor y consumen un turno.";
  mediaControls();
}
function clearMedia() {
  selectedAttachment = null;
  if (previewUrl) URL.revokeObjectURL(previewUrl);
  previewUrl = null;
  if (!$("attachment-preview")) return;
  $("attachment-preview").hidden = true;
  $("image-preview").removeAttribute("src");
  $("image-preview").hidden = true;
  $("audio-preview").pause();
  $("audio-preview").removeAttribute("src");
  $("audio-preview").load();
  $("audio-preview").hidden = true;
  $("image-file").value = "";
  $("audio-file").value = "";
}
function chooseFile(file, kind) {
  if (!file || !active || sending) return;
  const limit =
    kind === "image" ? mediaCaps.max_image_bytes : mediaCaps.max_audio_bytes;
  if (!file.size || file.size > limit) {
    notice(
      kind === "image"
        ? "La imagen debe pesar hasta 5 MB."
        : "El audio debe pesar hasta 2 MB y durar hasta 60 s.",
    );
    return;
  }
  if (!file.type) {
    const types = {
      m4a: "audio/mp4",
      mp3: "audio/mpeg",
      ogg: "audio/ogg",
      wav: "audio/wav",
      webm: "audio/webm",
    };
    const mime = types[file.name.split(".").pop().toLowerCase()];
    if (mime) file = new File([file], "audio", { type: mime });
  }
  clearMedia();
  pending = null;
  selectedAttachment = { file, kind };
  previewUrl = URL.createObjectURL(file);
  $("attachment-label").textContent =
    (kind === "audio"
      ? "Audio listo para enviar"
      : "Imagen lista para enviar") +
    " · " +
    (file.size / 1024).toFixed(0) +
    " KB";
  const preview = $(kind === "audio" ? "audio-preview" : "image-preview");
  preview.src = previewUrl;
  preview.hidden = false;
  $("attachment-preview").hidden = false;
  notice("Revisá el adjunto y presioná Enviar cuando esté listo.");
}
function encodeFile(file) {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = () => resolve(String(reader.result).split(",", 2)[1]);
    reader.onerror = () =>
      reject(new Error("No pudimos leer el archivo seleccionado."));
    reader.readAsDataURL(file);
  });
}
function stopRecording(discard = false) {
  clearTimeout(recordingTimer);
  if (recorder) {
    recorder.discard = discard;
    if (recorder.state !== "inactive") recorder.stop();
  }
  recordingStream?.getTracks().forEach((track) => track.stop());
  recordingStream = null;
}
if ($("image-file")) {
  for (const kind of ["image", "audio"])
    $(kind + "-file").addEventListener("change", (event) => {
      if (recorder || recordingStarting || !mediaCaps?.[kind]) return;
      chooseFile(event.target.files[0], kind);
    });
  $("remove-attachment").addEventListener("click", () => {
    clearMedia();
    pending = null;
    notice();
  });
  $("record").addEventListener("click", async () => {
    if (!active || sending) return;
    if (recorder) {
      stopRecording();
      return;
    }
    recordingStarting = true;
    mediaControls();
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      if (!active) {
        stream.getTracks().forEach((track) => track.stop());
        return;
      }
      recordingStream = stream;
      const mime = [
        "audio/webm;codecs=opus",
        "audio/ogg;codecs=opus",
        "audio/mp4",
      ].find((type) => MediaRecorder.isTypeSupported(type));
      const current = new MediaRecorder(
        stream,
        mime ? { mimeType: mime } : undefined,
      );
      const parts = [];
      let bytes = 0;
      recorder = current;
      current.ondataavailable = (event) => {
        parts.push(event.data);
        bytes += event.data.size;
        if (bytes > mediaCaps.max_audio_bytes) {
          stopRecording(true);
          notice("La grabación supera 2 MB. Probá un audio más corto.");
        }
      };
      current.onstop = () => {
        stopRecording(current.discard);
        recorder = null;
        $("record").textContent = "Grabar audio";
        mediaControls();
        if (!current.discard && active)
          chooseFile(
            new File(parts, "grabacion", {
              type: current.mimeType.split(";")[0],
            }),
            "audio",
          );
      };
      current.onerror = () => {
        stopRecording(true);
        notice("No pudimos grabar. Podés adjuntar un audio.");
      };
      current.start(250);
      $("record").textContent = "Detener grabación";
      notice("Grabando… Máximo 60 segundos. Detené y escuchá antes de enviar.");
      recordingTimer = setTimeout(() => stopRecording(), 59000);
    } catch (error) {
      stopRecording(true);
      recorder = null;
      notice(
        "No pudimos acceder al micrófono. Revisá el permiso o adjuntá un archivo de audio.",
      );
    } finally {
      recordingStarting = false;
      mediaControls();
    }
  });
  window.addEventListener("pagehide", () => {
    stopRecording(true);
    clearMedia();
  });
}
