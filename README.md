# 🎥 AI-Powered YouTube Summarizer & Q&A

> An end-to-end RAG pipeline that turns any YouTube video into an interactive knowledge base — summarize transcripts and ask questions, all powered by IBM WatsonX and LangChain.

---

## 📌 Project Overview

This project was built as part of the **IBM Agentic AI & RAG Certification** on [Skills Network](https://skills.network/), where I gained hands-on experience with Retrieval-Augmented Generation (RAG) architectures, LangChain pipelines, and deploying LLM-powered applications.

### What it does

- **Accepts a YouTube video URL** via a Gradio web interface
- **Fetches and processes** the video transcript automatically
- **Summarizes** the full transcript using IBM's `granite-3-2-8b-instruct` model on WatsonX
- **Answers user questions** about the video using a RAG pipeline — retrieving only the most relevant transcript segments before generating a response

### Tech Stack

| Layer | Technology |
|---|---|
| **LLM** | IBM WatsonX — `ibm/granite-3-2-8b-instruct` |
| **Orchestration** | LangChain |
| **Vector Store** | FAISS |
| **Embeddings** | WatsonX Embeddings |
| **Interface** | Gradio |
| **Transcript Fetching** | `youtube-transcript-api` |

---

## 🏗️ Architecture

```
YouTube URL
    │
    ▼
Transcript Fetcher
    │
    ▼
Text Chunker (LangChain RecursiveCharacterTextSplitter)
    │
    ▼
FAISS Vector Store  ◄──── WatsonX Embeddings
    │
    ├──► Summarization Chain ──► Full Summary
    │
    └──► QA Retrieval Chain ──► Contextual Answers
                  ▲
            User Question
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.11+
- An [IBM Cloud API Key](https://cloud.ibm.com/iam/apikeys)

---

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd "AI Youtube Summarizer QA"
```

---

### 2. Create & Activate a Virtual Environment

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python -m venv venv
source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -e .
```

> This installs the project in editable mode using `setup.py` or `pyproject.toml`. Make sure one of these exists in your project root. Alternatively, if you have a `requirements.txt`:
> ```bash
> pip install -r requirements.txt
> ```

---

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
IBM_API_KEY=your_ibm_cloud_api_key_here
```

> ⚠️ Never commit your `.env` file. Add it to `.gitignore`.

---

### 5. Launch the App

**Option A — Direct Python:**
```bash
python gradio_interface.py
```

**Option B — Shell Script:**
```bash
chmod +x run.sh
./run.sh
```

> The app will start locally at `http://127.0.0.1:7860`

---

### `run.sh` (for convenience)

```bash
#!/bin/bash
source venv/bin/activate
python gradio_interface.py
```

---

## 🖥️ Using the Interface

1. Paste a **YouTube video URL** into the input field
2. Click **"Summarize"** to generate a full transcript summary
3. Type any **question about the video** in the Q&A box
4. Click **"Ask"** to get a context-aware answer powered by RAG

---

## 📁 Project Structure

```
AI Youtube Summarizer QA/
├── gradio_interface.py      # Gradio UI entrypoint
├── chains/
│   ├── __init__.py          # Package init with relative imports
│   ├── summary_chain.py     # Summarization LangChain pipeline
│   └── qa_chain.py          # RAG-based Q&A pipeline
├── rag/
│   ├── ibm_llm.py           # WatsonX credentials & LLM setup
│   └── rag_setup.py         # FAISS vector store + embeddings
|   └── prompts.py           # prompts templates
├── .env                     # API keys (not committed)
├── run.sh                   # Convenience launch script
└── README.md
```

---

## 🎓 Learning Context

This project was developed as part of the **IBM Agentic AI and RAG Certification** on [IBM Skills Network](https://skills.network/). Through this program, I gained practical experience in:

- Designing and implementing **RAG (Retrieval-Augmented Generation)** pipelines
- Working with **LangChain** for chain orchestration and document processing
- Using **FAISS** for efficient vector similarity search
- Integrating **IBM WatsonX** foundation models via the `ibm-watsonx-ai` SDK
- Building interactive AI interfaces with **Gradio**

---

## 📄 License

This project is for educational and portfolio purposes.