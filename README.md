## PolyTalk AI — Smart Multilingual Translator (LLM Powered)

PolyTalk AI is a production-ready AI-powered multilingual translation API that automatically detects the source language and translates text intelligently using LLMs.

Built with FastAPI + OpenRouter + LangDetect and deployed on Render 🌐

# 🌍 Live Demo

👉 API Docs:
https://polytalk-agent.onrender.com/docs

👉 Base URL:
https://polytalk-agent.onrender.com

# ⚡ Features
🌐 Automatic Language Detection
🤖 LLM-powered Translation (OpenRouter)
🎯 Smart Target Language Selection
🚀 FastAPI-based REST API
☁️ Production Deployment (Render)
🔁 Consistent JSON Responses

# 🧠 How It Works
User sends input text
System detects source language
If target language is not provided:
English → French
Others → English
Text is translated using LLM
JSON response is returned

# 🔗 API Endpoint
POST /translate

# 📥 Request Format
{
  "text": "string",
  "target_language": "string (optional)"
}
# 📤 Response Format
{
  "original": "string",
  "detected_language": "string",
  "translated": "string",
  "target_language": "string",
  "status": "success"
}


# 🧪 Example
Request
{
  "text": "Hola amigo"
}
Response
{
  "original": "Hola amigo",
  "detected_language": "es",
  "translated": "Hello friend",
  "target_language": "en",
  "status": "success"
}

# 🛠 Tech Stack
FastAPI — Backend API framework
OpenRouter — LLM API (GPT-based models)
LangDetect — Language detection
Python — Core language
Render — Deployment

#📦 Installation (Local Setup)
git clone https://github.com/Subhajitdas99/Polytalk-Agent.git
cd Polytalk-Agent
pip install -r requirements.txt

#🔑 Environment Variables

Create a .env file:

OPENROUTER_API_KEY=your_api_key_here

# ▶️ Run Locally
uvicorn server:app --reload

Open:
👉 http://127.0.0.1:8000/docs

# ☁️ Deployment

Deployed on Render

Start command:

uvicorn server:app --host 0.0.0.0 --port 10000

# 📌 Use Cases
🌍 Multilingual chatbots
📱 Translation APIs for apps
🧠 AI assistants
🛠 Developer tools

# 📈 Future Improvements
🎙️ Voice translation (speech-to-text + TTS)
🌐 Frontend UI (React / Streamlit)
⚡ Streaming translation
🧠 Context-aware translation
# 🤝 Contributing

Contributions are welcome!
Feel free to fork and improve the project.

# 📄 License

This project is licensed under the MIT License.

# 👨‍💻 Author

Subhajit Das
AI/ML Engineer
🔗 GitHub: https://github.com/Subhajitdas99

# ⭐ Support

If you found this useful, please ⭐ the repo!

