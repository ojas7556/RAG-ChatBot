# 📄 RAG Q&A with Research Papers

## 🚀 Live Demo

👉 **Streamlit App:** https://rag-research-paper.streamlit.app/

---

## 🚀 Overview

This project is a **Retrieval-Augmented Generation (RAG) Question & Answer system** built using **LangChain, Streamlit, and FAISS**. It enables users to explore research papers interactively by generating embeddings and asking natural language questions. The system retrieves relevant document context and produces accurate responses using Large Language Models.

---

## ✨ Features

* 📑 Research paper PDF processing
* 🔎 Semantic chunking and embedding generation
* 🧠 FAISS vector database for similarity search
* 💬 Natural language Q&A over documents
* ⚡ Interactive Streamlit interface
* 🔗 Groq / OpenAI LLM integration

---

## 🏗️ Tech Stack

* **Frontend:** Streamlit
* **Framework:** LangChain
* **Vector Database:** FAISS
* **Embeddings:** OpenAI / HuggingFace
* **LLM Providers:** Groq / OpenAI
* **Language:** Python

---

## 📂 Project Structure

```
RAG-Q&A/
│
├── research-paper/        # Research PDFs
├── app.py                 # Streamlit application
├── requirements.txt       # Dependencies
├── .env                   # API keys (ignored)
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
venv\Scripts\activate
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

## ▶️ Run Locally

```bash
streamlit run app.py
```

---

## 🧪 Usage

1. Add research papers to **research-paper/** folder
2. Click **Document Embedding** to create vector database
3. Enter your question
4. Receive contextual answers from papers

---

## 🎯 Use Cases

* Research assistant
* Academic knowledge exploration
* Document intelligence systems
* Personal knowledge base chatbot

---

## 🔮 Future Enhancements

* Multi-file upload via UI
* Conversational memory
* Hybrid retrieval search
* Citation highlighting
* Cloud vector DB support

---

## 👤 Author

**Ojas Wankhede**
B.Tech Computer Science | AI Agents & MLOps Enthusiast

---

⭐ If this project helped you, consider starring the repository.
