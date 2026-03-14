# Riverwood Voice Agent

An AI-powered voice assistant for **Riverwood Estate** that allows users to ask questions about the project using **text or voice**.  
The assistant supports **English and Hindi conversations**, provides **voice responses**, and uses a **Retrieval-Augmented Generation (RAG)** pipeline to answer questions from a knowledge base.

---

## Demo Features

- Text chat with AI assistant
- Voice input using microphone
- Voice output using realistic male neural voices
- English and Hindi language support
- Knowledge-based answers using RAG
- Conversation memory for follow-up questions
- Attractive chat UI with typing animation
- Real-time voice responses

---

## Tech Stack

### Backend
- FastAPI
- LangChain
- LangGraph
- FAISS Vector Database
- Sentence Transformers
- Groq LLM (Llama 3.3 70B)

### Voice Processing
- Whisper (Speech-to-Text)
- Edge TTS (Neural Text-to-Speech)

### Frontend
- HTML
- CSS
- JavaScript

### Deployment
- Docker
- Render

---

## Architecture


Frontend (HTML + JS UI)
↓
FastAPI Backend
↓
LangGraph Agent
↓
Hybrid RAG Pipeline
↓
FAISS Vector Store
↓
Groq LLM
↓
Edge Neural TTS
↓
Voice Response to User


---

## Project Structure


riverwood-voice-agent
│
├── app
│ ├── agents
│ │ ├── riverwood_agent.py
│ │ ├── graph_builder.py
│ │ └── prompts.py
│ │
│ ├── api
│ │ ├── chat.py
│ │ ├── voice.py
│ │ └── health.py
│ │
│ ├── rag
│ │ ├── embedder.py
│ │ ├── vector_store.py
│ │ ├── retriever.py
│ │ └── ingest.py
│ │
│ ├── services
│ │ ├── llm_service.py
│ │ ├── stt_service.py
│ │ ├── tts_service.py
│ │ └── memory_service.py
│ │
│ ├── models
│ │ ├── request_models.py
│ │ └── response_models.py
│ │
│ ├── static
│ │ ├── index.html
│ │ ├── style.css
│ │ └── script.js
│ │
│ └── utils
│ ├── audio_utils.py
│ └── logger.py
│
├── data
│ ├── documents
│ │ └── riverwood_knowledge.txt
│ └── faiss_index
│
├── recordings
│
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── render.yaml
└── README.md


---

## How the System Works

### 1. User Input

Users can interact with the assistant through:

- Text input
- Voice input via microphone

---

### 2. Speech-to-Text

If voice input is used:

- Audio is converted to text using **Whisper STT**

---

### 3. Query Processing

The text query is processed by the **LangGraph agent**.

The agent:

- Stores conversation history
- Retrieves relevant knowledge from the vector database
- Sends the context to the LLM

---

### 4. Retrieval-Augmented Generation

Relevant knowledge chunks are retrieved from:


FAISS Vector Database


The system uses:

- Semantic search
- Hybrid retrieval (vector + keyword)

---

### 5. Response Generation

The **Groq LLM (Llama 3.3 70B)** generates a natural response based on:

- User question
- Retrieved knowledge
- Conversation history

---

### 6. Text-to-Speech

The generated answer is converted into voice using **Edge Neural TTS**.

Supported voices:

English:

en-IN-PrabhatNeural


Hindi:

hi-IN-MadhurNeural


---

## Language Support

The assistant supports **bilingual interaction**:

| Language | Voice |
|--------|--------|
| English | Indian Male Neural Voice |
| Hindi | Hindi Male Neural Voice |

Users can switch language from the dropdown.

---

## Running Locally

### 1 Install Dependencies


pip install -r requirements.txt


---

### 2 Create Environment Variables

Create `.env`


GROQ_API_KEY=your_groq_api_key


---

### 3 Run the Application


uvicorn app.main:app --reload


---

### 4 Open in Browser


http://127.0.0.1:8000


---

## Building the FAISS Index

The knowledge base is converted into embeddings using:


python -m app.rag.ingest


This creates the FAISS index automatically.

---

## Docker Deployment

Build the Docker image:


docker build -t riverwood-agent .


Run the container:


docker run -p 8000:8000 riverwood-agent


---

## Deployment on Render

Steps:

1. Push project to GitHub
2. Create new **Render Web Service**
3. Select **Docker deployment**
4. Connect the repository
5. Deploy

Render automatically builds and runs the application.

---

## Example Questions

Users can ask:


What is Riverwood Estate?

Where is the project located?

Tell me about EDC charges.

What plot sizes are available?

Is the project government approved?


---

## Future Improvements

- Automatic language detection
- Streaming AI responses
- Improved RAG reranking
- Live voice waveform UI
- Mobile responsive UI
- Multi-project real estate assistant

---

## Author

**Yatiraj Kulkarni**

GitHub:
https://github.com/Yatiraj12

Demo link:
https://riverwood-voice-agent.onrender.com
---

## License

This project is for educational and demonstration purposes.
