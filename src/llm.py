"""LLM backends. All return the raw text of one chat completion at temperature 0.

Backends
- llamacpp : local GGUF model via llama-cpp-python (no API key needed)
- openai   : OPENAI_API_KEY, model e.g. gpt-4o-mini
- anthropic: ANTHROPIC_API_KEY, model e.g. claude-sonnet-4-5
"""
import os


class LLM:
    def __init__(self, backend: str, model: str):
        self.backend = backend
        self.model = model
        if backend == "llamacpp":
            from llama_cpp import Llama
            self._llm = Llama(model_path=model, n_ctx=4096, n_threads=os.cpu_count(),
                              seed=0, verbose=False)
        elif backend == "openai":
            from openai import OpenAI
            self._llm = OpenAI()
        elif backend == "anthropic":
            import anthropic
            self._llm = anthropic.Anthropic()
        else:
            raise ValueError(f"unknown backend {backend}")

    @property
    def name(self) -> str:
        return f"{self.backend}:{os.path.basename(self.model)}"

    def chat(self, system: str, user: str, max_tokens: int = 200, schema=None) -> str:
        if self.backend == "llamacpp":
            out = self._llm.create_chat_completion(
                messages=[{"role": "system", "content": system},
                          {"role": "user", "content": user}],
                temperature=0.0, max_tokens=max_tokens,
                response_format={"type": "json_object", **({"schema": schema} if schema else {})})
            return out["choices"][0]["message"]["content"]
        if self.backend == "openai":
            out = self._llm.chat.completions.create(
                model=self.model, temperature=0, max_tokens=max_tokens,
                response_format={"type": "json_object"},
                messages=[{"role": "system", "content": system},
                          {"role": "user", "content": user}])
            return out.choices[0].message.content
        out = self._llm.messages.create(
            model=self.model, temperature=0, max_tokens=max_tokens, system=system,
            messages=[{"role": "user", "content": user}])
        return out.content[0].text
