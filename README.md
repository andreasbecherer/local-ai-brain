<div align="center">
  <img src="https://raw.githubusercontent.com/github/explore/80688e429a7d4ef2fca1e82350fe8e3517d3494d/topics/streamlit/streamlit.png" height="50">
  <img src="https://raw.githubusercontent.com/github/explore/80688e429a7d4ef2fca1e82350fe8e3517d3494d/topics/python/python.png" height="50">
  <img src="https://raw.githubusercontent.com/ollama/ollama/main/docs/ollama.png" height="50">

  <h1>🧠 Local AI Brain</h1>
  <p><b>Your 100% offline, privacy-first knowledge retrieval system.</b></p>
  
  <p>
    <a href="#features">Features</a> •
    <a href="#quickstart">Quickstart</a> •
    <a href="#how-it-works">How it Works</a> •
    <a href="#why-did-we-build-this">Why Local AI Brain?</a>
  </p>
</div>

---

## What is Local AI Brain?
Local AI Brain is a beautiful, one-click installable **Local RAG (Retrieval-Augmented Generation) System**. It allows you to chat with your private PDF documents using powerful open-source AI models, completely offline. 

**Zero data leaves your machine.** No API keys. No subscriptions. No privacy leaks. This is built for lawyers, doctors, researchers, and anyone dealing with highly sensitive data who cannot upload documents to ChatGPT.

## ✨ Features
- 🔒 **100% Privacy:** Complete air-gapped execution. Your sensitive documents never touch the cloud.
- 🚀 **1-Click Install:** No complex Docker setups or NodeJS builds. Just double click the `.bat` or `.command` file.
- 💅 **Stunning UI:** Glassmorphism, dark mode, and fluid animations built on top of a heavily customized Streamlit engine.
- 🧠 **Persistent Memory:** Uses FAISS vector databases to remember your documents across sessions. Upload once, chat forever.
- ⚡ **Ollama Powered:** Seamlessly integrates with Ollama to run models like `dolphin`, `llama3`, or `mistral` locally.

## 🚀 Quickstart (The 1-Click Magic)

### Prerequisites
1. Install [Python](https://www.python.org/downloads/) (Make sure to check "Add to PATH" during installation)
2. Install [Ollama](https://ollama.com/)
3. Start Ollama and pull your preferred model (e.g., `ollama pull dolphin3:8b`)

### Run it
Clone this repository and double-click the startup script for your OS:

**Windows:**
Double click `START_LOCAL_BRAIN_WINDOWS.bat`

**Mac/Linux:**
Double click `START_LOCAL_BRAIN_MAC.command`

*The script will automatically create a virtual environment, install the sleekest dependencies, and launch the app in your browser.*

## 🛠️ How it Works (Architecture)

**The Stack:** Python + Streamlit + LangChain + FAISS + Ollama

1. **Upload:** You drop a PDF into the glowing UI.
2. **Process:** Python chops the document into semantic chunks.
3. **Embed:** Ollama converts these chunks into vector embeddings.
4. **Store:** FAISS stores these vectors permanently on your hard drive (`./faiss_index`).
5. **Chat:** When you ask a question, the Local AI Brain searches FAISS for the most relevant chunks and feeds them to the local LLM to generate a precise answer.

## 💡 Why did we build this?
Many open-source "Chat with PDF" applications are either:
1. Tied to OpenAI's API (Privacy Nightmare)
2. Incredibly difficult to install (Docker compose, 15 environment variables, Node + Python backends)
3. Ugly.

**Local AI Brain** bridges the gap. It gives you the aesthetic feel of a premium $20/month SaaS, but with the brutal privacy and zero-cost benefits of local open-source software, accessible via a single double-click.

---
<div align="center">
  <i>Built with ❤️ for true privacy enthusiasts.</i>
</div>
