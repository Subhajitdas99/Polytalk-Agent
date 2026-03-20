from fastapi import FastAPI
from pydantic import BaseModel
from agent.translate import translate_text
from langdetect import detect

app = FastAPI()


class RequestModel(BaseModel):
    text: str
    target_language: str = "en"


def detect_language(text: str):
    try:
        return detect(text)
    except:
        return "unknown"


@app.post("/translate")
async def translate(request: RequestModel):
    if not request.text:
        return {"error": "No input provided"}

    detected_lang = detect_language(request.text)

    result = translate_text(request.text, request.target_language)

    return {
        "original": request.text,
        "detected_language": detected_lang,
        "translated": result,
        "target_language": request.target_language,
        "status": "success",
    }