"""Client LLM facultatif. Le prototype reste utilisable sans clé API."""
import os, time, json, urllib.request, urllib.error
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

class LLMError(RuntimeError): pass

class LLMClient:
    def __init__(self, api_key=None, model=None, max_retries=2, timeout=20):
        self.api_key = api_key if api_key is not None else os.getenv("ANTHROPIC_API_KEY", "")
        self.model = model or os.getenv("ANTHROPIC_MODEL", "claude-haiku-5-5")
        self.max_retries, self.timeout = max_retries, timeout

    def complete(self, system: str, messages: list[dict]) -> str:
        if not self.api_key:
            raise LLMError("Le modèle de langage n'est pas configuré. Le mode de réponse déterministe reste disponible.")
        payload = json.dumps({"model": self.model, "max_tokens": 700, "system": system, "messages": messages}).encode()
        req = urllib.request.Request("https://api.anthropic.com/v1/messages", data=payload,
             headers={"x-api-key": self.api_key, "anthropic-version": "2023-06-01", "content-type": "application/json"})
        last = None
        for attempt in range(self.max_retries + 1):
            try:
                with urllib.request.urlopen(req, timeout=self.timeout) as response:
                    data = json.loads(response.read().decode())
                return "\n".join(x.get("text", "") for x in data.get("content", []) if x.get("type") == "text").strip()
            except (urllib.error.URLError, TimeoutError, ValueError) as exc:
                last = exc
                if attempt < self.max_retries: time.sleep(0.5 * (attempt + 1))
        raise LLMError("Le service IA est momentanément indisponible. Réessayez plus tard.") from last
