# 📄 RAG Q&A with Research Papers

## 🚀 Overview

This project is a **Retrieval-Augmented Generation (RAG) Question & Answer system** built using **LangChain, Streamlit, and FAISS**. It allows users to upload research papers, generate embeddings, and ask natural language questions. The application retrieves relevant document context and produces accurate answers using Large Language Models.

---

## ✨ Features

* 📑 Upload and process research papers (PDF)
* 🔎 Semantic document chunking and embedding generation
* 🧠 FAISS vector database for fast similarity search
* 💬 Natural language question answering over documents
* ⚡ Interactive Streamlit UI
* 🔗 Support for Groq/OpenAI chat models

---

## 🏗️ Tech Stack

* **Frontend:** Streamlit
* **LLM Framework:** LangChain
* **Vector Store:** FAISS
* **Embeddings:** OpenAI / HuggingFace
* **LLM Providers:** Groq / OpenAI
* **Language:** Python

---

## 📂 Project Structure

```
RAG-Q&A/
│
├── research-paper/        # PDF research documents
├── app.py                 # Streamlit application
├── requirements.txt       # Dependencies
├── .env                   # API keys (not pushed)
├── .gitignore
└── README.md
```

---

## ⚙️ Installation

### 1️⃣ Clone repository

```bash
git clone https://github.com/ojas7556/RAG-ChatBot.git
cd RAG-ChatBot
```

### 2️⃣ Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Setup environment variables

Create `.env` file:

```
OPENAI_API_KEY=your_key
GROQ_API_KEY=your_key
```

---

## ▶️ Run Application

```bash
streamlit run app.py
```

---

## 🧪 How to Use

1. Place research PDFs inside **research-paper/** folder
2. Click **Document Embedding** to build vector DB
3. Enter your question
4. Get contextual answers from papers

---

## 🎯 Use Cases

* Research paper exploration
* Academic study assistant
* Document intelligence systems
* Knowledge base Q&A applications

---

## 🔮 Future Improvements

* Multi-document upload via UI
* Chat history memory
* Hybrid search (BM25 + vector)
* Cloud vector DB integration
* Citation highlighting

---

## 👤 Author

**Ojas Wankhede**
B.Tech Computer Science Student | AI & Agentic Systems Enthusiast

---

⭐ If you found this useful, consider giving the repository a star!
