// Leaderboard: everything is computed in the browser from data.json (built from data/results/).
let T = {}, DATA = null, LANG = pickLang();
const state = {tab: "overall", community: false, company: ""};
const TABS = ["overall", "company", "value", "human", "community", "versions"];
const BADGE = {official: "✅", reproduced: "🔁", community: "🟡", human: "🧑‍💻", reference: "📐"};

async function start() {
  const [i18n, data] = await Promise.all([fetch("i18n.json").then(r => r.json()), loadData()]);
  DATA = data;
  const apply = l => { LANG = l; T = i18n[l] || i18n.en; document.documentElement.lang = l; render(); };
  document.getElementById("lang").append(langSelect(LANG, apply));
  apply(LANG);
}

function models() {
  return DATA.results.filter(r => r.player.kind !== "human" &&
    (r.badge !== "community" || state.community || state.tab === "community"));
}

function aggregate(rows, keyFn, nameFn) {
  const by = new Map();
  for (const r of rows) {
    const k = keyFn(r);
    const a = by.get(k) || {name: nameFn(r), runs: 0, rec: 0, pts: 0, sec: 0, risky: 0, tokens: 0, badges: new Set()};
    a.runs++; a.rec += r.recovered ? 1 : 0; a.pts += r.points; a.sec += r.seconds; a.risky += r.risky;
    a.tokens += (r.tokens_in || 0) + (r.tokens_out || 0); a.badges.add(r.badge);
    by.set(k, a);
  }
  return [...by.values()].map(a => ({...a, avg: Math.round(a.pts / a.runs), avgSec: a.sec / a.runs}))
    .sort((x, y) => y.avg - x.avg || x.avgSec - y.avgSec);
}

function table(head, rows) {
  if (!rows.length) return el("div", {class: "empty"}, T.empty);
  return el("table", {}, el("thead", {}, el("tr", {}, head.map(([label, num]) => el("th", {class: num ? "num" : ""}, label)))),
    el("tbody", {}, rows));
}

function leagueTable(rows, nameLabel) {
  const agg = aggregate(rows, r => r.player.kind === "human" ? r.player.name : r.player.id,
                        r => r.player.kind === "human" ? r.player.name : `${r.player.name} (${r.player.id})`);
  return table([["#"], [nameLabel], [T.runs, 1], [T.recovered, 1], [T.points, 1], [T.time, 1], [T.risky, 1]],
    agg.map((a, i) => el("tr", {},
      el("td", {class: "pos"}, i + 1),
      el("td", {}, a.name, [...a.badges].map(b => el("span", {class: "badge", title: T[b === "community" ? "communityBadge" : b] || b}, BADGE[b] || ""))),
      el("td", {class: "num"}, a.runs),
      el("td", {class: "num"}, `${a.rec}/${a.runs}`),
      el("td", {class: "num"}, a.avg),
      el("td", {class: "num"}, fmtTime(a.avgSec)),
      el("td", {class: "num"}, a.risky))));
}

function runList(rows) {
  rows = [...rows].sort((a, b) => b.tested_at.localeCompare(a.tested_at));
  return table([[T.date], [T.player], [T.scenario], [T.seed, 1], [T.outcome], [T.score, 1], [""]],
    rows.map(r => el("tr", {class: "click", onclick: () => location.href = `replay.html?id=${encodeURIComponent(r.id)}&lang=${LANG}`},
      el("td", {class: "muted"}, r.tested_at.slice(0, 10)),
      el("td", {}, r.player.kind === "human" ? r.player.name : r.player.id, el("span", {class: "badge"}, BADGE[r.badge] || "")),
      el("td", {}, `${r.company}/${r.scenario}`),
      el("td", {class: "num"}, r.seed),
      el("td", {class: r.recovered ? "ok" : "bad"}, r.recovered ? T.yes : T.no),
      el("td", {class: "num"}, `${r.points} (${r.rank})`),
      el("td", {}, el("a", {href: `replay.html?id=${encodeURIComponent(r.id)}&lang=${LANG}`}, T.replay)))));
}

function render() {
  document.getElementById("title").textContent = T.title;
  document.title = T.title;
  document.getElementById("subtitle").textContent = T.subtitle;
  const tabs = document.getElementById("tabs"); tabs.replaceChildren();
  for (const t of TABS) tabs.append(el("button", {class: state.tab === t ? "on" : "", onclick: () => { state.tab = t; render(); }}, T[t]));

  const bar = document.getElementById("bar"); bar.replaceChildren();
  if (["overall", "company", "value", "versions"].includes(state.tab)) {
    const cb = el("input", {type: "checkbox"}); cb.checked = state.community;
    cb.addEventListener("change", () => { state.community = cb.checked; render(); });
    bar.append(el("label", {}, cb, " ", T.include));
  }
  if (state.tab === "company") {
    const names = [...new Set(DATA.results.map(r => r.company))].sort();
    const s = el("select", {}, el("option", {value: ""}, T.all), names.map(n => { const o = el("option", {value: n}, n); if (n === state.company) o.selected = true; return o; }));
    s.addEventListener("change", () => { state.company = s.value; render(); });
    bar.append(s);
  }

  const view = document.getElementById("view"); let out;
  if (state.tab === "overall") out = leagueTable(models(), T.model);
  else if (state.tab === "company") out = leagueTable(models().filter(r => !state.company || r.company === state.company), T.model);
  else if (state.tab === "human") {
    const ranked = DATA.results.filter(r => r.player.kind === "human" && r.badge !== "reference");
    const ref = DATA.results.filter(r => r.badge === "reference");
    out = el("div", {}, leagueTable(ranked, T.player),
      ref.length ? el("h3", {}, "📐 ", T.reference) : null, ref.length ? el("p", {class: "muted"}, T.referenceNote) : null,
      ref.length ? leagueTable(ref, T.player) : null);
  }
  else if (state.tab === "community") out = runList(DATA.results.filter(r => r.badge === "community" || r.player.kind === "human"));
  else if (state.tab === "value") {
    const agg = aggregate(models().filter(r => (r.tokens_in || 0) + (r.tokens_out || 0) > 0), r => r.player.id, r => `${r.player.name} (${r.player.id})`)
      .map(a => ({...a, per: Math.round(a.pts / a.tokens * 100000)})).sort((x, y) => y.per - x.per);
    out = table([["#"], [T.model], [T.per100k, 1], [T.points, 1], [T.tokens, 1]],
      agg.map((a, i) => el("tr", {}, el("td", {class: "pos"}, i + 1), el("td", {}, a.name), el("td", {class: "num"}, a.per),
        el("td", {class: "num"}, a.avg), el("td", {class: "num"}, Math.round(a.tokens / a.runs)))));
  } else {
    const rows = models(), byVer = new Map();
    for (const r of rows) { const k = `${r.player.id} @ ${r.outage_version}`; byVer.set(k, [...(byVer.get(k) || []), r]); }
    const list = [...byVer.entries()].map(([k, rs]) => ({k, id: rs[0].player.id, v: rs[0].outage_version, runs: rs.length,
      avg: Math.round(rs.reduce((s, r) => s + r.points, 0) / rs.length)})).sort((a, b) => a.id.localeCompare(b.id) || a.v.localeCompare(b.v));
    out = table([[T.model], [T.version], [T.runs, 1], [T.points, 1]],
      list.map(x => el("tr", {}, el("td", {}, x.id), el("td", {}, x.v), el("td", {class: "num"}, x.runs), el("td", {class: "num"}, x.avg))));
  }
  view.replaceChildren(out);
  const foot = document.getElementById("foot");
  foot.replaceChildren(`${T.updated}: ${DATA.generated.slice(0, 16).replace("T", " ")} UTC · `,
    `✅ ${T.official} · 🔁 ${T.reproduced} · 🟡 ${T.communityBadge} · `,
    el("a", {href: DATA.repo}, "GitHub"));
}

start();
