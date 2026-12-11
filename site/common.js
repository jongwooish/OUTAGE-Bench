// Shared by the leaderboard and the replay page. Every value from a result goes through
// el() and text nodes, never raw HTML strings, because names and commands come from submissions.
const LANGS = ["en", "ko", "ja", "zh-CN", "fr", "es"];
const LANG_NAMES = {en: "English", ko: "한국어", ja: "日本語", "zh-CN": "简体中文", fr: "Français", es: "Español"};

function el(tag, attrs, ...kids) {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs || {})) {
    if (k === "class") e.className = v; else if (k.startsWith("on")) e.addEventListener(k.slice(2), v); else e.setAttribute(k, v);
  }
  for (const k of kids.flat()) if (k !== null && k !== undefined) e.append(k instanceof Node ? k : String(k));
  return e;
}

function pickLang() {
  const q = new URLSearchParams(location.search).get("lang");
  if (LANGS.includes(q)) return q;
  try { const s = localStorage.getItem("lang"); if (LANGS.includes(s)) return s; } catch (e) {}
  const n = (navigator.language || "en");
  return LANGS.find(l => n === l) || LANGS.find(l => n.startsWith(l.split("-")[0])) || "en";
}

function langSelect(current, onChange) {
  const s = el("select", {"aria-label": "Language"}, LANGS.map(l => {
    const o = el("option", {value: l}, LANG_NAMES[l]); if (l === current) o.selected = true; return o; }));
  s.addEventListener("change", () => { try { localStorage.setItem("lang", s.value); } catch (e) {} onChange(s.value); });
  return s;
}

function fmtTime(sec) { sec = Math.round(sec); return `${Math.floor(sec / 60)}m ${String(sec % 60).padStart(2, "0")}s`; }

async function loadData() { const r = await fetch("data.json", {cache: "no-cache"}); return r.json(); }
