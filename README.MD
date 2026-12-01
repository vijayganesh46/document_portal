# 📄 Document Portal

TO CHECK THE OUTPUT GO THROUGH THIS LINK 
https://drive.google.com/file/d/1h7EVn__XpY-EnH671QEcwlkJ0HJjKC7_/view?usp=drive_link

An **AI-powered Document Portal**

---

## 🚀 Project Overview

The **Document Portal** is a centralized, intelligent platform for managing and understanding digital documents. It solves common challenges such as scattered file storage, slow manual searches, inconsistent document formats, and lack of semantic understanding.

The system enables users to:

* Upload documents securely
* Perform AI-driven document analysis
* Compare documents semantically
* Chat with documents using natural language (RAG-based)
## ✨ Key Features

### 📄 Document Analysis

* Upload PDF documents
* Automatic extraction of:

  * Title, author, dates, language, page count
  * Summary and sentiment tone
* Metadata and content analysis using AI

### 🔍 Semantic Search

* Vector-based document retrieval using **FAISS**
* Keyword-free, meaning-based search

### 📑 Document Comparison

* AI-powered semantic comparison of two documents
* Detects:

  * Added, removed, and modified sections
  * Paraphrased and rewritten content
* Generates similarity scores and comparison reports

### 💬 Document Chat (RAG)

* Ask natural language questions about documents
* Context-aware responses grounded in document content
* Supports follow-up (multi-turn) queries

### 🔐 Robust & Secure Design

* Role-ready architecture
* Error handling with structured logging
* No raw stack traces exposed to users

---

## 🧠 AI & Technology Stack

### Backend

* **FastAPI / Flask** – REST APIs
* **FAISS** – Vector similarity search
* **LangChain** – RAG pipeline support
* **Transformers / PyTorch** – Embedding generation

### Frontend

* **Streamlit** – Interactive UI
* HTML / CSS (custom styling)

### AI & NLP

* Text embedding models
* Chunk-based document processing
* Semantic similarity (cosine distance)

### Storage & Indexing

* Local file storage (`data/`, `archive/`)
* FAISS vector index (`faiss_index/`)
* Metadata storage (JSON-based)
---

## 📂 Project Structure

```bash
document-portal/
│── api/                 # FastAPI endpoints
│── model/               # AI models & loaders
│── prompt/              # Prompt templates
│── utils/               # Helper utilities
│── logger/              # Structured logging
│── exception/           # Custom exceptions
│── config/              # Configuration files
│── faiss_index/         # Vector index storage
│── data/                # Uploaded documents
│── templates/           # HTML templates
│── static/              # CSS / JS assets
│── streamlit_ui.py      # Frontend UI
│── requirements.txt
│── Dockerfile
│── README.md
```

---

## ⚙️ Setup & Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/vijayganesh46/document_portal.git
cd document_portal
```

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Environment Variables

Copy `.env.example` to `.env`, then add the local API keys:

```env
GOOGLE_API_KEY=your_google_api_key
GROQ_API_KEY=your_groq_api_key
LLM_PROVIDER=groq
```

Keep `.env` private; it is ignored by Git.

### 5️⃣ Run Backend API

```bash
uvicorn api.main:app --reload
```

### 6️⃣ Run Frontend UI

```bash
streamlit run streamlit_ui.py
```

---

## 🖥️ User Interface

* Clean, dark-mode Streamlit UI
* Tabs:

  * Document Analysis
  * Document Compare
  * Doc Chat
* Scrollable, JSON-style result output
* Loading indicators and safe error messages

---

## 📊 Final Output

* Structured document analysis results
* Semantic comparison reports
* Context-aware chat responses
* Detailed backend logs for traceability

---

## 🧩 Challenges Addressed

* Reliable text extraction from complex PDFs
* Efficient embedding generation for large documents
* FAISS index optimization
* Model loading failures with fallback strategies
* Frontend-backend latency handling
* Semantic (not keyword-based) document comparison

## 🎓 Learning Outcomes

* End-to-end AI system development
* Semantic search and vector databases
* Retrieval-Augmented Generation (RAG)
* FastAPI backend design
* Streamlit UI development
* Logging, exception handling, and scalability

## 👤 Author

**PAKKI BHARGAVA SHANMUKA SAI**
B.Tech – Computer Science & Engineering
Lendi Institute of Engineering and Technology

---

## 🏗️ Architecture

- **Streamlit UI** provides document upload and interactive workflows.
- **FastAPI** exposes document analysis, comparison, and RAG endpoints.
- **PyMuPDF/pypdf** extract text from uploaded PDFs and supported documents.
- **Groq** supplies the configured chat/comparison language model.
- **Google Generative AI** supplies document embeddings.
- **FAISS** stores and retrieves document chunks for semantic search.
- **LangChain** builds the structured analysis and RAG chains.

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/health` | Backend health check |
| `POST` | `/analyze` | Extract metadata and summarize a PDF |
| `POST` | `/compare` | Perform page-wise comparison of two PDFs |
| `POST` | `/chat/index` | Upload documents and build a FAISS session index |
| `POST` | `/chat/query` | Ask a question against an indexed session |

API documentation is available at `http://127.0.0.1:8000/docs`.

## 🪟 Windows Quick Start

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt

Copy-Item .env.example .env
# Add valid GOOGLE_API_KEY and GROQ_API_KEY values to .env

python -m uvicorn api.main:app --reload --host 127.0.0.1 --port 8000
```

Start Streamlit in a second terminal:

```powershell
.\.venv\Scripts\python.exe -m streamlit run streamlit_ui.py --server.address 127.0.0.1 --server.port 8501
```

