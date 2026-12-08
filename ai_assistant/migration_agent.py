import os
from openai import OpenAI
from ai_assistant.prompts import SYSTEM_PROMPT


def explain_migration(question: str) -> str:

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise RuntimeError("GROQ_API_KEY is not configured.")

    client = OpenAI(
        api_key=api_key,
        base_url="https://api.groq.com/openai/v1"
    )

    response = client.chat.completions.create(
        model=os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": question[:6000]},
        ],
        temperature=0.2,
    )

    result = response.choices[0].message.content

    if not result or not result.strip():
        raise RuntimeError("Groq returned an empty response.")

    return result
