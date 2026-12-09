"""Terminal screens for people: add a model without editing files, pick models to run."""
import getpass

from . import models, providers


def ask(prompt, default=None, inp=input):
    suffix = f" [{default}]" if default not in (None, "") else ""
    answer = inp(f"{prompt}{suffix}: ").strip()
    return answer or (default or "")


def choose(prompt, options, inp=input, out=print):
    """Numbered menu. Returns the index of the chosen option."""
    for i, label in enumerate(options, 1):
        out(f"  {i:>2}) {label}")
    while True:
        a = inp(f"{prompt} (1-{len(options)}): ").strip()
        if a.isdigit() and 1 <= int(a) <= len(options):
            return int(a) - 1
        out("  please type one of the numbers")


def add_model(inp=input, out=print, secret=getpass.getpass, http=providers.http_json):
    """Ask a few questions and save the model. Returns the Model."""
    out("\nAdd a model - nothing to code, just answer.\n")
    keys = list(models.PRESETS)
    preset = keys[choose("Which provider", [models.PRESETS[k]["label"] for k in keys], inp, out)]
    p = models.PRESETS[preset]
    base_url = p["base_url"]
    if preset == "custom":
        base_url = ask("Server address (ends with /v1)", "http://localhost:8000/v1", inp)
    key_env = p["key_env"]
    if preset == "custom":
        key_env = ask("Environment variable with the API key (empty if none)", "", inp)

    if key_env:
        draft = models.Model("draft", p["style"], "x", base_url, key_env)
        if draft.key():
            out(f"  using the key in {key_env}")
        else:
            out(f"  No key found in {key_env}.")
            key = secret(f"  Paste the API key (hidden; kept only on this PC in {models.secrets_file()}), "
                         "or press Enter to set it later: ").strip()
            if key:
                models.save_secret(key_env, key)

    probe = models.Model("probe", p["style"], "x", base_url, key_env)
    names = []
    try:
        names = probe.provider(http).list_models()
    except providers.ProviderError as exc:
        out(f"  (could not load the model list: {exc})")
    if names:
        shown = names[:40]
        out(f"\n{len(names)} models available" + (" - showing 40, or type an id" if len(names) > 40 else ""))
        for i, n in enumerate(shown, 1):
            out(f"  {i:>2}) {n}")
        a = ask("Model number or id", inp=inp)
        model_id = shown[int(a) - 1] if a.isdigit() and 1 <= int(a) <= len(shown) else a
    else:
        model_id = ask("Model id (as the provider writes it, e.g. claude-opus-5-5)", inp=inp)
    if not model_id:
        raise ValueError("no model chosen")
    name = ask("Name to show in results", model_id, inp)
    m = models.from_preset(preset, model_id, name, base_url=base_url, key_env=key_env)
    models.add(m)
    out(f"\nSaved: {m.describe()}")
    out(f"Run it:  ./outage bench --model \"{m.name}\"")
    return m


def pick(available, inp=input, out=print, limit=10):
    """Checklist: type numbers separated by spaces. Only models that are ready can be picked."""
    out(f"\nPick up to {limit} models (numbers separated by spaces). [x] = ready, [ ] = key missing\n")
    groups = [("Recommended (Top 10)", "recommended"), ("Yours", "added"), ("Found on this PC", "local")]
    index = []
    for title, src in groups:
        items = [m for m in available if m.source == src]
        if not items:
            continue
        out(f" {title}")
        for m in items:
            index.append(m)
            mark = "x" if m.ready() else " "
            key = "" if m.ready() else f"   <- set {m.key_env}"
            out(f"  {len(index):>2}) [{mark}] {m.describe()}{key}")
    if not index:
        out("No models yet. Add one:  ./outage model add")
        return []
    while True:
        raw = inp("\nModels to run: ").replace(",", " ").split()
        picked, bad = [], []
        for tok in raw:
            if tok.isdigit() and 1 <= int(tok) <= len(index):
                m = index[int(tok) - 1]
                if m not in picked:
                    (picked if m.ready() else bad).append(m)
        if bad:
            out("  These need a key first: " + ", ".join(m.name for m in bad))
        if len(picked) > limit:
            out(f"  At most {limit} at a time - you picked {len(picked)}.")
            continue
        if picked:
            return picked
        out("  Pick at least one model that is ready.")
