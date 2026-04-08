from __future__ import annotations

import os

def generate_answer(prompt: str) -> str:
    # Production hook: replace with actual OpenAI client call.
    # Fallback keeps the project runnable even without an API key.
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not api_key:
        return "Demo response: configure OPENAI_API_KEY to enable live model generation."

    try:
        from openai import OpenAI
        client = OpenAI(api_key=api_key)
        completion = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You answer strictly from provided context."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.2,
        )
        return completion.choices[0].message.content or ""
    except Exception as exc:
        return f"LLM error fallback: {exc}"
