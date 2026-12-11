// The local web screen. Values from the API go through text nodes only, never raw HTML.
const TOKEN = new URLSearchParams(location.search).get("token") || "";
const LANGS = ["en", "ko", "ja", "zh-CN", "fr", "es"];
const LANG_NAMES = {en: "English", ko: "한국어", ja: "日本語", "zh-CN": "简体中文", fr: "Français", es: "Español"};
let T = {}, I18N = {}, STATE = null, picked = new Set(), chosenScen = new Set(), polling = null;

function el(tag, attrs, ...kids) {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs || {})) {
    if (k === "class") e.className = v; else if (k.startsWith("on")) e.addEventListener(k.slice(2), v);
    else if (v === true) e.setAttribute(k, ""); else if (v !== false && v !== null) e.setAttribute(k, v);
  }
  for (const k of kids.flat()) if (k !== null && k !== undefined) e.append(k instanceof Node ? k : String(k));
  return e;
}
const $ = id => document.getElementById(id);
const fmt = s => `${Math.floor(s / 60)}m ${String(Math.round(s) % 60).padStart(2, "0")}s`;
function msg(id, text, ok) { const m = $(id); m.textContent = text || ""; m.className = "msg " + (ok ? "ok" : "err"); }

async function api(path, body) {
  const r = await fetch(path, {method: body ? "POST" : "GET", headers: {"X-Token": TOKEN, "Content-Type": "application/json"},
                               body: body ? JSON.stringify(body) : undefined});
  const data = await r.json();
  if (!r.ok) throw new Error(data.error || r.statusText);
  return data;
}

function pickLang() {
  try { const s = localStorage.getItem("lang"); if (LANGS.includes(s)) return s; } catch (e) {}
  const n = navigator.language || "en";
  return LANGS.find(l => n === l) || LANGS.find(l => n.startsWith(l.split("-")[0])) || "en";
}

function applyLang(l) {
  T = I18N[l] || I18N.en; document.documentElement.lang = l;
  document.querySelectorAll("[data-t]").forEach(e => { e.textContent = T[e.dataset.t] || e.textContent; });
  $("modelId").placeholder = T.modelPh; $("name").placeholder = T.namePh;
  renderAll();
}

function renderAll() { if (STATE) { renderModels(); renderPick(); renderScenarios(); renderStatus(); presetChanged(); } loadResults(); }

function renderStatus() {
  const g = STATE.game;
  $("status").textContent = `v${STATE.version} · ${T.game}: ` + (g ? `${g.company}/${g.scenario} - ${g.status}` + (g.points !== null ? ` - ${g.points} (${g.rank})` : "") : T.noGame);
}

function renderModels() {
  const rows = STATE.models.map(m => el("tr", {},
    el("td", {}, m.name), el("td", {class: "muted"}, m.where),
    el("td", {class: m.ready ? "ok" : "bad"}, m.ready ? T.ready : `${T.needs}: ${m.key_env}`),
    el("td", {class: "muted"}, T[m.source] || m.source),
    el("td", {}, m.source === "added" ? el("button", {class: "plain", onclick: async () => { await api("/api/models/remove", {name: m.name}); refresh(); }}, T.remove) : "")));
  $("models").replaceChildren(el("table", {}, el("tbody", {}, rows)));
  const sel = $("preset"), cur = sel.value;
  sel.replaceChildren(...STATE.presets.map(p => el("option", {value: p.id}, p.label)));
  if (cur) sel.value = cur;
}

function presetChanged() {
  const p = STATE.presets.find(x => x.id === $("preset").value) || STATE.presets[0];
  $("url").hidden = !p.custom_url;
  $("key").hidden = !p.needs_key && !p.custom_url;
  const has = STATE.models.some(m => m.key_env && m.key_env === p.key_env && m.ready);
  $("key").placeholder = has ? `${p.key_env}: ${T.keyHas}` : T.keyPh;
}

function renderPick() {
  const box = $("pick");
  box.replaceChildren(...STATE.models.map(m => {
    const cb = el("input", {type: "checkbox", disabled: !m.ready}); cb.checked = picked.has(m.name);
    cb.addEventListener("change", () => {
      if (cb.checked && picked.size >= STATE.max_pick) { cb.checked = false; msg("runMsg", T.tooMany); return; }
      cb.checked ? picked.add(m.name) : picked.delete(m.name); msg("runMsg", "");
    });
    return el("label", {class: m.ready ? "" : "off", title: m.where}, cb, " ", m.name);
  }));
}

function renderScenarios() {
  $("scenarios").replaceChildren(...STATE.scenarios.map(s => {
    const key = s.id, cb = el("input", {type: "checkbox"}); cb.checked = chosenScen.has(key);
    cb.addEventListener("change", () => cb.checked ? chosenScen.add(key) : chosenScen.delete(key));
    const icon = {easy: "🟢", normal: "🟡", hard: "🔴"}[s.difficulty] || "";
    return el("label", {}, cb, ` ${icon} ${s.company}/${s.id}`);
  }));
}

async function loadResults() {
  let data; try { data = await api("/api/results"); } catch (e) { return; }
  if (!data.results.length) { $("results").replaceChildren(el("p", {class: "muted"}, T.none)); return; }
  const rows = data.results.map(r => {
    const cb = el("input", {type: "checkbox", "data-file": r.file}); cb.checked = !r.sent && false;
    return el("tr", {class: "click"},
      el("td", {}, cb),
      el("td", {}, r.who), el("td", {}, `${r.company}/${r.scenario}`), el("td", {class: "num"}, r.seed),
      el("td", {class: r.recovered ? "ok" : "bad"}, r.recovered ? T.yes : T.no),
      el("td", {class: "num"}, `${r.points} (${r.rank})`), el("td", {class: "num"}, fmt(r.seconds)),
      el("td", {class: "muted"}, r.sent ? T.sent : ""),
      el("td", {}, el("a", {href: "#", onclick: ev => { ev.preventDefault(); showReplay(r); }}, T.commands)));
  });
  $("results").replaceChildren(el("table", {},
    el("thead", {}, el("tr", {}, ["", T.who, T.scenario, T.seed, T.outcome, T.score, T.time, "", ""].map(h => el("th", {}, h)))),
    el("tbody", {}, rows)));
}

function showReplay(r) {
  const box = $("replay"); box.hidden = false;
  box.replaceChildren(el("b", {}, `${r.who} — ${r.company}/${r.scenario} (seed ${r.seed})`),
    r.commands.length ? el("ol", {class: "cmds"}, r.commands.map(c => { const i = c.indexOf("$ ");
      return el("li", {}, el("span", {class: "node"}, i > 0 ? c.slice(0, i + 2) : ""), i > 0 ? c.slice(i + 2) : c); }))
      : el("p", {class: "muted"}, T.none));
  box.scrollIntoView({behavior: "smooth"});
}

async function pollJob() {
  const j = await api("/api/job");
  const log = $("log"); log.hidden = !j.lines.length; log.textContent = j.lines.join("\n"); log.scrollTop = log.scrollHeight;
  $("start").disabled = j.running; $("start").textContent = j.running ? T.running : T.start;
  if (!j.running && polling) { clearInterval(polling); polling = null; loadResults(); refresh(); }
}

async function refresh() { STATE = await api("/api/state"); renderAll(); }

function wire() {
  $("preset").addEventListener("change", presetChanged);
  $("load").addEventListener("click", async () => {
    try {
      const d = await api("/api/models/list", {preset: $("preset").value, key: $("key").value, base_url: $("url").value});
      $("modelList").replaceChildren(...d.models.map(m => el("option", {value: m})));
      msg("addMsg", `${d.models.length} models`, true);
    } catch (e) { msg("addMsg", e.message); }
  });
  $("save").addEventListener("click", async () => {
    try {
      const d = await api("/api/models/add", {preset: $("preset").value, model: $("modelId").value, name: $("name").value,
                                              key: $("key").value, base_url: $("url").value});
      $("key").value = ""; msg("addMsg", `${T.saved}: ${d.saved}`, true); refresh();
    } catch (e) { msg("addMsg", e.message); }
  });
  $("start").addEventListener("click", async () => {
    if (!picked.size) { msg("runMsg", T.pickOne); return; }
    const seeds = $("seeds").value.split(/[ ,]+/).filter(Boolean).map(Number).filter(n => Number.isInteger(n));
    try {
      const d = await api("/api/run", {models: [...picked], scenarios: [...chosenScen], seeds,
                                       max_steps: +$("steps").value, max_minutes: +$("minutes").value});
      msg("runMsg", `${d.runs} run(s). ${T.cost}`, true);
      if (!polling) polling = setInterval(pollJob, 2000); pollJob();
    } catch (e) { msg("runMsg", e.message); }
  });
  $("submit").addEventListener("click", async () => {
    const files = [...document.querySelectorAll("#results input[type=checkbox]:checked")].map(c => c.dataset.file);
    try {
      const d = await api("/api/submit", {files});
      $("subBox").hidden = false; $("subText").value = d.text; $("form").href = d.form;
      msg("subMsg", d.left_out.map(x => `${T.leftOut} ${x.file}: ${x.errors.join("; ")}`).join("\n"), !d.left_out.length);
      loadResults();
    } catch (e) { msg("subMsg", e.message); }
  });
  $("copy").addEventListener("click", async () => {
    $("subText").select();
    try { await navigator.clipboard.writeText($("subText").value); } catch (e) { document.execCommand("copy"); }
    $("copy").textContent = T.copied; setTimeout(() => { $("copy").textContent = T.copy; }, 1500);
  });
}

async function main() {
  I18N = await fetch("i18n.json").then(r => r.json());
  let lang = pickLang();
  const s = el("select", {"aria-label": "Language"}, LANGS.map(l => { const o = el("option", {value: l}, LANG_NAMES[l]); if (l === lang) o.selected = true; return o; }));
  s.addEventListener("change", () => { try { localStorage.setItem("lang", s.value); } catch (e) {} applyLang(s.value); });
  $("lang").append(s);
  wire();
  T = I18N[lang] || I18N.en;
  await refresh();
  applyLang(lang);
  const j = await api("/api/job"); if (j.running) polling = setInterval(pollJob, 2000);
}
main().catch(e => { document.body.prepend(el("p", {class: "msg err"}, e.message)); });
