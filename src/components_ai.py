# src/components_ai.py
"""
Optional AI tip provider. If OPENAI_API_KEY is present and the OpenAI SDK is installed,
we'll call OpenAI; otherwise we fall back to a mock response.

Usage from glue:
  from src.components_ai import tip
  print(tip("pomodoro", provider="openai"))
"""
from typing import Optional
import os

# Optional dep (safe import)
try:
    from openai import OpenAI
except Exception:
    OpenAI = None  # type: ignore

class TipError(Exception):
    pass

def _clean_one_line(text: str, max_len: int = 240) -> str:
    s = " ".join((text or "").strip().split())
    return (s[: max_len - 1] + "…") if len(s) > max_len else s

def tip(topic: str, provider: str = "mock", model: str = "gpt-4o-mini",
        system: Optional[str] = "Be brief and clear.") -> str:
    """
    Returns a short tip string for a topic.
    provider: 'openai' | 'mock'
    """
    topic = (topic or "focus technique").strip()
    p = provider.lower().strip()

    if p != "openai":
        return f"[mock tip] {topic}: break it into small steps and keep it simple."

    # OpenAI path
    if OpenAI is None:
        return f"(AI unavailable) SDK not installed. Using mock: {topic}: keep it simple."

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return f"(AI unavailable) Missing OPENAI_API_KEY. Try mock for now."

    try:
        client = OpenAI(api_key=api_key)
        resp = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": f"Give one short practical tip about: {topic}."},
            ],
            temperature=0.2,
            max_tokens=100,
        )
        content = (resp.choices[0].message.content or "").strip()
        return _clean_one_line(content)
    except Exception as e:
        return f"(AI error: {e}) Falling back to mock: {topic}: plan it in small steps."
