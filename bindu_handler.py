from agent.translate import translate_text


async def handle_task(message: dict):
    """
    Bindu-compatible handler
    """
    try:
        text = message.get("content", "")
        target_lang = message.get("target_lang", "en")

        if not text:
            return {"error": "No input provided"}

        translated = translate_text(text, target_lang)

        return {
            "original": text,
            "translated": translated,
            "target_language": target_lang,
            "status": "success",
        }

    except Exception as e:
        return {"error": str(e)}