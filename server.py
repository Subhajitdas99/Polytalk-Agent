from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
from agent.translate import translate_text
from langdetect import detect

app = FastAPI(
    title="PolyTalk Agent",
    description="AI-powered multilingual translation agent",
    version="2.0.0"
)


# ✅ Request Model
class TranslateRequest(BaseModel):
    text: str
    target_language: Optional[str] = None


# ✅ Response Model
class TranslateResponse(BaseModel):
    original: str
    detected_language: str
    translated: str
    target_language: str
    status: str


# ✅ Language Detection
def detect_language(text: str) -> str:
    try:
        return detect(text)
    except Exception:
        return "unknown"


@app.get("/")
def root():
    return {
        "agent": "PolyTalk",
        "status": "running",
        "capabilities": ["translation", "language-detection"]
    }


@app.post("/translate", response_model=TranslateResponse)
async def translate(req: TranslateRequest):
    if not req.text:
        return {
            "original": "",
            "detected_language": "unknown",
            "translated": "",
            "target_language": "en",
            "status": "error"
        }

    # 🔍 Detect language
    detected_lang = detect_language(req.text)

    # 🔥 fallback using LLM
    if detected_lang in ["unknown", "so"]:
        from agent.translate import detect_language_llm
        detected_lang = detect_language_llm(req.text)

    # 🚀 Auto target logic
    if req.target_language:
        target_lang = req.target_language
    else:
        if detected_lang == "en":
            target_lang = "fr"
        else:
            target_lang = "en"

    # 🛑 Force string (extra safety)
    target_lang = str(target_lang)

    # 🤖 Translate
    translated = translate_text(req.text, target_lang)

    return {
        "original": req.text,
        "detected_language": detected_lang,
        "translated": translated,
        "target_language": target_lang,  # ✅ FIXED
        "status": "success"
    }