"""Which models you can run: the recommended list, the ones you added, and local AI.

Your models live in ~/.config/outage-bench/models.json (never in the repository).
API keys are read from environment variables. If you paste a key into the wizard it is
kept in ~/.config/outage-bench/secrets.json, readable only by you.
"""
import json
import os
import stat
import tomllib
from dataclasses import asdict, dataclass, field
from pathlib import Path

from . import providers

HERE = Path(__file__).resolve().parent

# Providers the wizard knows: API style, address and the environment variable for the key.
PRESETS = {
    "anthropic":  {"label": "Anthropic (Claude)", "style": "anthropic", "base_url": "https://api.anthropic.com", "key_env": "ANTHROPIC_API_KEY"},
    "openai":     {"label": "OpenAI (GPT)", "style": "openai", "base_url": "https://api.openai.com/v1", "key_env": "OPENAI_API_KEY"},
    "gemini":     {"label": "Google (Gemini)", "style": "gemini", "base_url": "https://generativelanguage.googleapis.com/v1beta", "key_env": "GEMINI_API_KEY"},
    "xai":        {"label": "xAI (Grok)", "style": "openai", "base_url": "https://api.x.ai/v1", "key_env": "XAI_API_KEY"},
    "deepseek":   {"label": "DeepSeek", "style": "openai", "base_url": "https://api.deepseek.com/v1", "key_env": "DEEPSEEK_API_KEY"},
    "openrouter": {"label": "OpenRouter (one key, many models; ':free' models cost nothing)", "style": "openai", "base_url": "https://openrouter.ai/api/v1", "key_env": "OPENROUTER_API_KEY"},
    "github":     {"label": "GitHub Models (free with a GitHub account, rate-limited)", "style": "openai", "base_url": "https://models.github.ai/inference", "key_env": "GITHUB_TOKEN"},
    "groq":       {"label": "Groq (free plan, open models)", "style": "openai", "base_url": "https://api.groq.com/openai/v1", "key_env": "GROQ_API_KEY"},
    "ollama":     {"label": "Ollama (local, no key)", "style": "openai", "base_url": "http://localhost:11434/v1", "key_env": ""},
    "lmstudio":   {"label": "LM Studio (local, no key)", "style": "openai", "base_url": "http://localhost:1234/v1", "key_env": ""},
    "custom":     {"label": "Other OpenAI-compatible server", "style": "openai", "base_url": "", "key_env": ""},
}


def config_dir():
    base = os.environ.get("XDG_CONFIG_HOME") or str(Path.home() / ".config")
    return Path(base) / "outage-bench"


@dataclass
class Model:
    name: str
    style: str
    model: str
    base_url: str = ""
    key_env: str = ""
    extra: dict = field(default_factory=dict)
    source: str = "added"          # added | recommended | local

    def key(self):
        if not self.key_env:
            return ""
        return os.environ.get(self.key_env) or load_secrets().get(self.key_env, "")

    def ready(self):
        """Can it run now? (a key is set, or none is needed)"""
        return not self.key_env or bool(self.key())

    def provider(self, http=providers.http_json):
        return providers.make(self.style, self.model, self.key(), self.base_url or None, self.extra, http)

    def describe(self):
        where = self.base_url.split("//")[-1].split("/")[0] if self.base_url else self.style
        return f"{self.name}  ({self.model} @ {where})"


def from_preset(preset, model, name=None, base_url=None, key_env=None, extra=None, source="added"):
    p = PRESETS.get(preset)
    if not p:
        raise ValueError(f"unknown provider '{preset}' (use: {', '.join(PRESETS)})")
    return Model(name=name or model, style=p["style"], model=model, base_url=base_url or p["base_url"],
                 key_env=p["key_env"] if key_env is None else key_env, extra=extra or {}, source=source)


# --- files ----------------------------------------------------------------------
def models_file():
    return config_dir() / "models.json"


def secrets_file():
    return config_dir() / "secrets.json"


def load_added():
    try:
        data = json.loads(models_file().read_text())
    except (OSError, ValueError):
        return []
    return [Model(**{**m, "source": "added"}) for m in data.get("models", [])]


def save_added(items):
    config_dir().mkdir(parents=True, exist_ok=True)
    data = {"models": [{k: v for k, v in asdict(m).items() if k != "source"} for m in items]}
    models_file().write_text(json.dumps(data, indent=2) + "\n")


def add(model):
    items = [m for m in load_added() if m.name != model.name]
    items.append(model)
    save_added(items)


def remove(name):
    items = load_added()
    kept = [m for m in items if m.name != name]
    save_added(kept)
    return len(kept) != len(items)


def load_secrets():
    try:
        return json.loads(secrets_file().read_text())
    except (OSError, ValueError):
        return {}


def save_secret(env_name, value):
    config_dir().mkdir(parents=True, exist_ok=True)
    data = load_secrets()
    data[env_name] = value
    f = secrets_file()
    f.write_text(json.dumps(data, indent=2) + "\n")
    f.chmod(stat.S_IRUSR | stat.S_IWUSR)    # 600: only you can read it


def recommended():
    data = tomllib.loads((HERE / "roster.toml").read_text())
    return [from_preset(m["preset"], m["model"], m["name"], source="recommended") for m in data["model"]]


# --- local AI -------------------------------------------------------------------
def detect_local(http=providers.http_json):
    """Models served by Ollama or LM Studio on this machine (empty if none is running)."""
    found = []
    try:
        tags = http("http://localhost:11434/api/tags", None, {}, timeout=2, retries=0)
        found += [from_preset("ollama", m["name"], f"{m['name']} (Ollama)", source="local")
                  for m in tags.get("models", []) if m.get("name")]
    except providers.ProviderError:
        pass
    try:
        lm = http("http://localhost:1234/v1/models", None, {}, timeout=2, retries=0)
        found += [from_preset("lmstudio", m["id"], f"{m['id']} (LM Studio)", source="local")
                  for m in lm.get("data", []) if m.get("id")]
    except providers.ProviderError:
        pass
    return found


def everything(http=providers.http_json):
    """Recommended, then yours, then local - without duplicates (same model id and address)."""
    seen, out = set(), []
    for m in recommended() + load_added() + detect_local(http):
        k = (m.model, m.base_url)
        if k not in seen:
            seen.add(k)
            out.append(m)
    return out


def find(name, http=providers.http_json):
    for m in everything(http):
        if name in (m.name, m.model):
            return m
    return None
