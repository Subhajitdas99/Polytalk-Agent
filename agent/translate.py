from openai import OpenAI
import os

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)


def translate_text(text: str, target_language: str) -> str:
    """Translate text using LLM"""
    try:
        response = client.chat.completions.create(
            model="openai/gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": "You are a translator. Only return translated text."
                },
                {
                    "role": "user",
                    "content": f"Translate to {target_language}: {text}"
                }
            ]
        )

        return response.choices[0].message.content.strip()

    except Exception as e:
        return f"ERROR: {str(e)}"


def detect_language_llm(text: str) -> str:
    """Detect language using LLM"""
    try:
        response = client.chat.completions.create(
            model="openai/gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": "Detect language and return only code like en, fr, es."
                },
                {
                    "role": "user",
                    "content": text
                }
            ]
        )

        return response.choices[0].message.content.strip().lower()

    except Exception:
        return "unknown"