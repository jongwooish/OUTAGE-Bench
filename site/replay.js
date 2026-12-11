// Replay: one result, its numbers and every command the player ran, in order.
let LANG = pickLang();

async function start() {
  const [i18n, data] = await Promise.all([fetch("i18n.json").then(r => r.json()), loadData()]);
  const id = new URLSearchParams(location.search).get("id");
  const r = data.results.find(x => x.id === id);
  const apply = l => { LANG = l; render(i18n[l] || i18n.en, r); };
  document.getElementById("lang").append(langSelect(LANG, apply));
  apply(LANG);
}

function render(T, r) {
  document.documentElement.lang = LANG;
  const back = document.getElementById("back");
  back.textContent = "← " + T.back; back.href = `index.html?lang=${LANG}`;
  const view = document.getElementById("view");
  if (!r) { document.getElementById("title").textContent = T.replay; view.replaceChildren(el("div", {class: "empty"}, T.empty)); return; }
  const who = r.player.kind === "human" ? r.player.name : `${r.player.name} (${r.player.id})`;
  document.getElementById("title").textContent = `${who} — ${r.company}/${r.scenario}`;
  document.title = `${T.replay}: ${who}`;
  const fact = (label, value, cls) => el("div", {}, el("span", {}, label), el("b", {class: cls || ""}, value));
  const facts = el("div", {class: "card facts"},
    fact(T.outcome, r.recovered ? T.yes : T.no, r.recovered ? "ok" : "bad"),
    fact(T.score, `${r.points} (${r.rank})`),
    fact(T.duration, fmtTime(r.seconds)),
    fact(T.risky, r.risky, r.risky ? "bad" : ""),
    fact(T.scenario, `${r.company}/${r.scenario} (${r.difficulty})`),
    fact(T.seed, r.seed),
    fact(T.date, r.tested_at.slice(0, 16).replace("T", " ")),
    fact(T.submitted, r.submitted_by || "—"),
    fact(T.pack, r.scenario_pack),
    fact(T.version, r.outage_version));
  const cmds = (r.commands || []).map(line => {
    const i = line.indexOf("$ ");
    const node = i > 0 ? line.slice(0, i) : "", cmd = i > 0 ? line.slice(i + 2) : line;
    return el("li", {class: (r.risky_commands || []).includes(line) ? "risky" : ""}, el("span", {class: "node"}, node ? node + "$ " : ""), cmd);
  });
  view.replaceChildren(facts, el("div", {class: "card"}, el("h3", {}, T.commands),
    cmds.length ? el("ol", {class: "cmds"}, cmds) : el("p", {class: "muted"}, T.noCommands)));
}

start();
