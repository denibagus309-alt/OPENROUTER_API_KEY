import os, httpx


class LLMClient:
    def __init__(self, model: str | None = None):
        self.model = model or os.getenv("LLM_MODEL", "meta-llama/llama-3.3-70b-instruct:free")
        self.key = os.getenv("OPENROUTER_API_KEY")
        if not self.key:
            raise RuntimeError("OPENROUTER_API_KEY belum diisi (env/secrets)")

    async def complete(self, system: str, prompt: str) -> str:
        headers = {"Authorization": f"Bearer {self.key}",
                   "Content-Type": "application/json"}
        body = {"model": self.model, "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": prompt}]}
        async with httpx.AsyncClient(timeout=180) as c:
            r = await c.post("https://openrouter.ai/api/v1/chat/completions",
                             headers=headers, json=body)
            r.raise_for_status()
            return r.json()["choices"][0]["message"]["content"]
