"""Talk to a model through one of three API styles, with the standard library only.

    openai     OpenAI-compatible chat completions: OpenAI, xAI, DeepSeek, OpenRouter,
               and local servers (Ollama, LM Studio, vLLM ...)
    anthropic  Anthropic Messages API
    gemini     Google Gemini generateContent

Every provider keeps the conversation in its own native format and offers the same
three calls: start(system, user), step() -> Reply, add_results([(call, text), ...]).
"""
import json
import time
import urllib.error
import urllib.request
from dataclasses import dataclass, field

USER_AGENT = "OUTAGE-Bench"


class ProviderError(Exception):
    pass


@dataclass
class ToolCall:
    id: str
    name: str
    args: dict


@dataclass
class Reply:
    text: str = ""
    calls: list = field(default_factory=list)
    tokens_in: int = 0
    tokens_out: int = 0


def http_json(url, body=None, headers=None, timeout=300, retries=3, method=None):
    """POST (or GET when body is None) JSON and return the decoded answer. Retries 429/5xx."""
    data = json.dumps(body).encode() if body is not None else None
    hdrs = {"User-Agent": USER_AGENT, **(headers or {})}
    if data is not None:
        hdrs["Content-Type"] = "application/json"
    for attempt in range(retries + 1):
        req = urllib.request.Request(url, data=data, headers=hdrs, method=method)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode() or "{}")
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode(errors="replace")[:500]
            if exc.code in (429, 500, 502, 503, 504, 529) and attempt < retries:
                time.sleep(5 * (attempt + 1))
                continue
            raise ProviderError(f"HTTP {exc.code} from {url.split('?')[0]}: {detail}") from None
        except (urllib.error.URLError, TimeoutError) as exc:
            if attempt < retries:
                time.sleep(3 * (attempt + 1))
                continue
            raise ProviderError(f"cannot reach {url.split('?')[0]}: {exc}") from None
    raise ProviderError("unreachable")


class OpenAICompat:
    style = "openai"

    def __init__(self, model, key="", base_url="https://api.openai.com/v1", extra=None, http=http_json):
        self.model, self.key, self.base = model, key, base_url.rstrip("/")
        self.extra, self.http = extra or {}, http
        self.messages = []

    def _headers(self):
        return {"Authorization": f"Bearer {self.key}"} if self.key else {}

    def start(self, system, user):
        self.messages = [{"role": "system", "content": system}, {"role": "user", "content": user}]

    def step(self, tools):
        body = {"model": self.model, "messages": self.messages,
                "tools": [{"type": "function", "function": t} for t in tools], **self.extra}
        out = self.http(f"{self.base}/chat/completions", body, self._headers())
        try:
            msg = out["choices"][0]["message"]
        except (KeyError, IndexError):
            raise ProviderError(f"unexpected answer: {str(out)[:300]}") from None
        self.messages.append({k: v for k, v in msg.items() if v is not None})
        calls = []
        for tc in msg.get("tool_calls") or []:
            fn = tc.get("function", {})
            try:
                args = json.loads(fn.get("arguments") or "{}")
            except json.JSONDecodeError:
                args = {}
            calls.append(ToolCall(tc.get("id", fn.get("name", "")), fn.get("name", ""), args))
        usage = out.get("usage") or {}
        return Reply(msg.get("content") or "", calls, usage.get("prompt_tokens", 0),
                     usage.get("completion_tokens", 0))

    def add_results(self, results):
        for call, text in results:
            self.messages.append({"role": "tool", "tool_call_id": call.id, "content": text})

    def nudge(self, text):
        self.messages.append({"role": "user", "content": text})

    def list_models(self):
        if self.base.endswith("/inference"):     # GitHub Models keeps its list in a catalog
            out = self.http(self.base.removesuffix("/inference") + "/catalog/models", None, self._headers(),
                            timeout=20, retries=0)
            items = out if isinstance(out, list) else out.get("data", [])
            return sorted(m.get("id", "") for m in items if m.get("id"))
        out = self.http(f"{self.base}/models", None, self._headers(), timeout=20, retries=0)
        return sorted(m.get("id", "") for m in out.get("data", []) if m.get("id"))


class Anthropic:
    style = "anthropic"
    VERSION = "2023-06-01"

    def __init__(self, model, key="", base_url="https://api.anthropic.com", extra=None, http=http_json):
        self.model, self.key, self.base = model, key, base_url.rstrip("/")
        self.extra, self.http = extra or {}, http
        self.system, self.messages = "", []

    def _headers(self):
        return {"x-api-key": self.key, "anthropic-version": self.VERSION}

    def start(self, system, user):
        self.system = system
        self.messages = [{"role": "user", "content": user}]

    def step(self, tools):
        body = {"model": self.model, "max_tokens": 8192, "system": self.system, "messages": self.messages,
                "tools": [{"name": t["name"], "description": t["description"], "input_schema": t["parameters"]}
                          for t in tools], **self.extra}
        out = self.http(f"{self.base}/v1/messages", body, self._headers())
        content = out.get("content")
        if content is None:
            raise ProviderError(f"unexpected answer: {str(out)[:300]}")
        self.messages.append({"role": "assistant", "content": content})
        text = "".join(b.get("text", "") for b in content if b.get("type") == "text")
        calls = [ToolCall(b["id"], b["name"], b.get("input") or {}) for b in content if b.get("type") == "tool_use"]
        usage = out.get("usage") or {}
        return Reply(text, calls, usage.get("input_tokens", 0), usage.get("output_tokens", 0))

    def add_results(self, results):
        self.messages.append({"role": "user", "content": [
            {"type": "tool_result", "tool_use_id": call.id, "content": text} for call, text in results]})

    def nudge(self, text):
        self.messages.append({"role": "user", "content": text})

    def list_models(self):
        out = self.http(f"{self.base}/v1/models?limit=100", None, self._headers(), timeout=20, retries=0)
        return sorted(m.get("id", "") for m in out.get("data", []) if m.get("id"))


class Gemini:
    style = "gemini"

    def __init__(self, model, key="", base_url="https://generativelanguage.googleapis.com/v1beta",
                 extra=None, http=http_json):
        self.model, self.key, self.base = model, key, base_url.rstrip("/")
        self.extra, self.http = extra or {}, http
        self.system, self.contents = "", []

    def _headers(self):
        return {"x-goog-api-key": self.key}

    def start(self, system, user):
        self.system = system
        self.contents = [{"role": "user", "parts": [{"text": user}]}]

    def step(self, tools):
        body = {"systemInstruction": {"parts": [{"text": self.system}]}, "contents": self.contents,
                "tools": [{"functionDeclarations": tools}], **self.extra}
        model = self.model if self.model.startswith("models/") else f"models/{self.model}"
        out = self.http(f"{self.base}/{model}:generateContent", body, self._headers())
        try:
            content = out["candidates"][0]["content"]
        except (KeyError, IndexError):
            raise ProviderError(f"unexpected answer: {str(out)[:300]}") from None
        content.setdefault("role", "model")
        self.contents.append(content)   # kept whole, so thought signatures go back unchanged
        parts = content.get("parts", [])
        text = "".join(p.get("text", "") for p in parts if "text" in p and not p.get("thought"))
        calls = [ToolCall(f"{i}-{p['functionCall']['name']}", p["functionCall"]["name"],
                          p["functionCall"].get("args") or {})
                 for i, p in enumerate(parts) if "functionCall" in p]
        usage = out.get("usageMetadata") or {}
        return Reply(text, calls, usage.get("promptTokenCount", 0), usage.get("candidatesTokenCount", 0))

    def add_results(self, results):
        self.contents.append({"role": "user", "parts": [
            {"functionResponse": {"name": call.name, "response": {"result": text}}} for call, text in results]})

    def nudge(self, text):
        self.contents.append({"role": "user", "parts": [{"text": text}]})

    def list_models(self):
        out = self.http(f"{self.base}/models?pageSize=200", None, self._headers(), timeout=20, retries=0)
        return sorted(m.get("name", "").removeprefix("models/") for m in out.get("models", [])
                      if "generateContent" in m.get("supportedGenerationMethods", []))


STYLES = {"openai": OpenAICompat, "anthropic": Anthropic, "gemini": Gemini}


def make(style, model, key="", base_url=None, extra=None, http=http_json):
    cls = STYLES.get(style)
    if not cls:
        raise ProviderError(f"unknown API style '{style}' (use: {', '.join(STYLES)})")
    kwargs = {"extra": extra, "http": http}
    if base_url:
        kwargs["base_url"] = base_url
    return cls(model, key, **kwargs)
