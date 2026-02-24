# Enterprise Knowledge AI Assistant (RAG-Based System)

A Retrieval-Augmented Generation (RAG) based document intelligence system that enables secure PDF upload, semantic indexing, and context-aware question answering using LLMs.

---

## 🚀 Overview

The Enterprise Knowledge AI Assistant allows users to:

- Upload PDF documents
- Convert documents into vector embeddings
- Perform semantic retrieval using FAISS
- Generate grounded responses using LLMs (Groq LLaMA)
- Restrict queries to specific documents (Single-Document Authority Mode)
- Delete indexed documents securely

This system simulates how enterprise internal knowledge assistants operate while maintaining structured retrieval control.

---

## 🏗 Architecture

The system follows a three-layer RAG architecture:

### 1️⃣ Ingestion Layer
- PDF parsing using `PyPDFLoader`
- Text chunking using `RecursiveCharacterTextSplitter`
- Embedding generation using `sentence-transformers/all-MiniLM-L6-v2`
- Vector storage using `FAISS`

### 2️⃣ Retrieval Layer
- Vector similarity search
- Optional hybrid retrieval (BM25 + vector search)
- MMR (Max Marginal Relevance) for diverse context selection
- Single-document authority mode to prevent cross-document contamination

### 3️⃣ Generation Layer
- Context-grounded response generation using Groq-hosted LLaMA models
- Only retrieved chunks are sent to the LLM to minimize hallucination

---

## 🧠 Key Features

- 📂 Dynamic PDF upload & indexing
- 🔍 Semantic search over document embeddings
- 🎯 Manual or automatic document selection
- 🗑 Document deletion (vector + source file)
- ⚡ Fast inference using Groq API
- 🔐 Local embedding storage (privacy-aware design)
- 🛡 Error handling for non-readable PDFs

---

## 🛠 Tech Stack

**Backend**
- FastAPI
- LangChain
- FAISS
- HuggingFace Embeddings

**Frontend**
- Streamlit

**LLM**
- Groq (LLaMA models)

---

## 📦 Installation

### 1️⃣ Clone the repository


```bash
git clone https://github.com/YOUR_USERNAME/enterprise-rag-assistant.git
cd enterprise-rag-assistant
2️⃣ Create virtual environment
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
3️⃣ Install dependencies
pip install -r requirements.txt
4️⃣ Set Environment Variables

Create a .env file:

GROQ_API_KEY=your_api_key_here


▶ Running the Application
Start Backend
uvicorn app.main:app --reload
Start Frontend
streamlit run frontend.py
🔐 Privacy Considerations

Documents are embedded and stored locally.

Only retrieved context is sent to the LLM.

API-based LLM usage can be replaced with locally hosted models for enterprise deployments.

📈 Future Improvements

OCR integration for scanned PDFs

Distributed vector database (Pinecone / Weaviate)

Authentication & role-based access

Usage analytics dashboard

Containerized deployment with Docker

📚 What I Learned

End-to-end RAG pipeline design

Embedding optimization & chunking strategies

Tradeoffs between multi-document and single-document retrieval

LLM grounding and hallucination mitigation

Backend–frontend API orchestration

👤 Author

Kalpana Singh
Artificial Intelligence & Full-Stack Developer


```bash
git clone https://github.com/YOUR_USERNAME/enterprise-rag-assistant.git
cd enterprise-rag-assistant
