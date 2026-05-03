🎥 VIDEO_CHAT – AI Video Understanding & Chat System

An intelligent video processing application that allows users to upload videos, extract audio, generate transcripts, and interact with the content using AI-powered question answering.

🚀 Features
📤 Video Upload – Upload local video files
🎧 Audio Extraction & Transcription – Uses Whisper for speech-to-text
✂️ Smart Chunking – Splits transcript into meaningful segments
🧠 Vector Search (RAG) – Uses embeddings for semantic retrieval
💬 Chat with Video – Ask questions about video content
⚡ FastAPI Backend – High-performance API handling
🎨 Streamlit Frontend – Simple and interactive UI
🏗️ Architecture
VIDEO_CHAT/
│
├── backend/
│   ├── main.py             
│   ├── routes/              
│   ├── ChromaDB
    ├── services/
│   │   ├── prompts.py
│   │   ├── vectorDB.py
│   │   └── transcript
│   └── media/
│
├── frontend/
│   ├── app.py               
│
└── README.md

⚙️ Tech Stack

Backend
FastAPI
Whisper (Speech-to-Text)
LangChain
GroqAI
ChromaDB (Vector Store)

Frontend
Streamlit(AI)

Embeddings (HuggingFace/OpenAI)

Retrieval-Augmented Generation (RAG)
🔄 Workflow
User uploads a video
Backend extracts audio
Whisper generates transcript
Transcript is split into embedded and store in vector DB
User asks questions
Relevant Transcript  retrieved → AI generates answer

⚙️ Installation & Setup
1. Clone Repository
git clone https://github.com/shubhamacharya77/VIDEO_CHAT.git
cd VIDEO_CHAT
2. Backend Setup
cd backend
pip install -r requirements.txt
uvicorn main:app --reload

3. Frontend Setup
cd frontend
pip install -r requirements.txt
streamlit run app.py

📡 API Endpoints (Example)
Method	Endpoint	Description
POST	/video_upload	Upload video
POST	/chat	Ask questions

💡 Use Cases

🎓 Education (lecture understanding)
🎬 Content summarization
🧑‍💻 Developer tools (video debugging)
📊 AI-based media analysis
🔮 Future Improvements
🎥 Live video streaming support
📊 Better UI with React
🔐 Authentication system
📁 Multi-video memory
🧠 Advanced LLM integration
👨‍💻 Author

Shubham Acharya
GitHub: https://github.com/shubhamacharya77