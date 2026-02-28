import streamlit as st
import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

# --- Konfiguration ---
FAISS_PATH = "./faiss_index"
MODEL_NAME = "dolphin3:8b"

# Verzeichnis für FAISS-Index erstellen, falls nicht vorhanden
if not os.path.exists(FAISS_PATH):
    os.makedirs(FAISS_PATH)

# Initialisierung der Embeddings
embeddings = OllamaEmbeddings(model=MODEL_NAME)

# --- Session State Initialisierung ---
if "processed_files" not in st.session_state:
    processed = set()
    if os.path.exists(os.path.join(FAISS_PATH, "index.faiss")):
        try:
            temp_db = FAISS.load_local(FAISS_PATH, embeddings, allow_dangerous_deserialization=True)
            for doc_id in temp_db.docstore._dict:
                doc = temp_db.docstore.search(doc_id)
                if "source" in doc.metadata:
                    processed.add(os.path.basename(doc.metadata["source"]))
        except Exception:
            pass
    st.session_state.processed_files = processed

# --- App Layout ---
st.set_page_config(page_title="Local AI Brain", layout="wide", page_icon="🧠")

# --- Custom CSS Injection ---
st.markdown("""
    <style>
    /* Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    /* Global Typography & Colors */
    html, body, [class*="css"]  {
        font-family: 'Inter', sans-serif;
    }
    
    /* Dark Theme Core */
    :root {
        --background-primary: #0F172A; /* Slate 900 */
        --background-secondary: #1E293B; /* Slate 800 */
        --accent-primary: #6366F1; /* Indigo 500 */
        --accent-hover: #4F46E5; /* Indigo 600 */
        --text-main: #F8FAFC !important; /* Slate 50 */
        --text-muted: #94A3B8 !important; /* Slate 400 */
        --border-subtle: #334155; /* Slate 700 */
    }

    /* Force global text color on ALL elements to prevent black on black */
    * {
        color: var(--text-main);
    }
    .stApp > header {
        background-color: transparent;
    }

    /* Hide Default Streamlit UI Elements */
    #MainMenu {visibility: hidden;}
    header {visibility: hidden;}
    footer {visibility: hidden;}
    .stDeployButton {display:none;}
    
    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background-color: var(--background-secondary) !important;
        border-right: 1px solid var(--border-subtle);
    }
    
    /* Main Content Area */
    .stApp {
        background-color: var(--background-primary) !important;
        color: var(--text-main) !important;
    }
    
    /* Text Input Elements and Default Markdown */
    p, span, div, label, .stMarkdown {
        color: var(--text-main) !important;
    }
    /* Muted text overrides */
    .st-emotion-cache-1wivap2, [data-testid="stText"] {
        color: var(--text-muted) !important;
    }

    /* Headings */
    h1, h2, h3 {
        color: var(--text-main) !important;
        font-weight: 600 !important;
        letter-spacing: -0.02em;
    }
    
    /* Glassmorphism Buttons */
    .stButton>button {
        background: linear-gradient(135deg, var(--accent-primary) 0%, var(--accent-hover) 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.5rem 1rem;
        font-weight: 500;
        transition: all 0.2s ease;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
    }
    .stButton>button:hover {
        transform: translateY(-1px);
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
        color: white;
        border: none;
    }

    /* Chat Bubbles */
    [data-testid="stChatMessage"] {
        background-color: transparent;
        padding: 1.5rem;
        border-radius: 12px;
        margin-bottom: 1rem;
        border: 1px solid rgba(255, 255, 255, 0.05);
    }
    
    [data-testid="stChatMessage"][data-baseweb="assistant"] {
        background-color: rgba(30, 41, 59, 0.5); /* Subtle dark background for assistant */
        border-left: 4px solid var(--accent-primary);
    }

    [data-testid="stChatMessage"] p {
        color: var(--text-main);
        font-size: 1rem;
        line-height: 1.6;
    }

    /* Chat Input */
    [data-testid="stChatInput"] {
        border-radius: 12px;
        background-color: var(--background-secondary) !important;
        border: 1px solid var(--border-subtle) !important;
    }
    [data-testid="stChatInput"] textarea {
        color: var(--text-main) !important;
        background-color: transparent !important;
    }
    [data-testid="stChatInput"]:focus-within {
        border-color: var(--accent-primary) !important;
        box-shadow: 0 0 0 1px var(--accent-primary) !important;
    }

    /* File Uploader Drag & Drop Area */
    [data-testid="stFileUploaderDropzone"] {
        background-color: rgba(30, 41, 59, 0.5) !important;
        border: 2px dashed var(--border-subtle) !important;
        border-radius: 12px;
        transition: all 0.3s ease;
    }
    [data-testid="stFileUploaderDropzone"] section {
        color: var(--text-main) !important;
    }
    [data-testid="stFileUploaderDropzone"]:hover {
        border-color: var(--accent-primary) !important;
        background-color: rgba(99, 102, 241, 0.05) !important;
    }
    /* Small text in Uploader */
    [data-testid="stFileUploaderDropzone"] small {
        color: var(--text-muted) !important;
    }
    
    /* Tabs */
    [data-baseweb="tab-list"] {
        gap: 2rem;
        background-color: transparent;
    }
    [data-baseweb="tab"] {
        color: var(--text-muted) !important;
        font-weight: 500;
        padding-bottom: 0.5rem;
        background-color: transparent !important;
    }
    [data-baseweb="tab"][aria-selected="true"] {
        color: var(--accent-primary) !important;
        border-bottom-color: var(--accent-primary) !important;
    }

    /* Info Boxes / Alerts */
    [data-testid="stAlert"] {
        background-color: rgba(99, 102, 241, 0.1) !important;
        border: 1px solid rgba(99, 102, 241, 0.2) !important;
        color: var(--text-main) !important;
        border-radius: 8px;
    }
    [data-testid="stAlert"] p {
        color: var(--text-main) !important;
    }
    
    /* Metrics / Status */
    [data-testid="stMetricValue"], [data-testid="stMetricValue"] > div {
        color: var(--text-main) !important;
    }
    [data-testid="stMetricLabel"], [data-testid="stMetricLabel"] > div {
        color: var(--text-muted) !important;
    }

    /* Dividers */
    hr {
        border-color: var(--border-subtle);
        opacity: 0.5;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("🧠 Local AI Brain")
st.markdown("<p style='color: #94A3B8; font-size: 1.1rem; margin-top: -10px; margin-bottom: 2rem;'>Your 100% offline, privacy-first knowledge retrieval system.</p>", unsafe_allow_html=True)

tab1, tab2 = st.tabs(["📁 Knowledge Base", "💬 Chat"])

# --- Tab 1: Knowledge Base ---
with tab1:
    st.header("Upload Document")
    uploaded_file = st.file_uploader("Select a PDF file", type="pdf")

    if uploaded_file and uploaded_file.name not in st.session_state.processed_files:
        # Temporäres Speichern der Datei
        temp_file_path = f"./temp_{uploaded_file.name}"
        with open(temp_file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        try:
            with st.spinner("Processing PDF..."):
                # 1. Dokument laden
                loader = PyPDFLoader(temp_file_path)
                docs = loader.load()

                # 2. Text splitten
                text_splitter = RecursiveCharacterTextSplitter(
                    chunk_size=1000,
                    chunk_overlap=100
                )
                chunks = text_splitter.split_documents(docs)

                # 3. In FAISS speichern (persistent & merging)
                new_db = FAISS.from_documents(
                    documents=chunks,
                    embedding=embeddings
                )
                
                # Prüfen ob bereits eine DB existiert
                if os.path.exists(os.path.join(FAISS_PATH, "index.faiss")):
                    existing_db = FAISS.load_local(FAISS_PATH, embeddings, allow_dangerous_deserialization=True)
                    existing_db.merge_from(new_db)
                    existing_db.save_local(FAISS_PATH)
                else:
                    new_db.save_local(FAISS_PATH)
                
                st.session_state.processed_files.add(uploaded_file.name)
                st.success(f"Success: '{uploaded_file.name}' processed and saved permanently.")
                st.rerun() # Seite neu laden um Liste zu aktualisieren
        
        except Exception as e:
            st.error(f"Error processing: {str(e)}")
        
        finally:
            # Temporäre Datei löschen
            if os.path.exists(temp_file_path):
                os.remove(temp_file_path)

    # --- Datenbank-Status ---
    st.divider()
    st.subheader("📊 Stored Documents")
    
    if os.path.exists(os.path.join(FAISS_PATH, "index.faiss")):
        db_check = FAISS.load_local(FAISS_PATH, embeddings, allow_dangerous_deserialization=True)
        # Quellen extrahieren
        sources = set()
        for doc_id in db_check.docstore._dict:
            doc = db_check.docstore.search(doc_id)
            if "source" in doc.metadata:
                sources.add(os.path.basename(doc.metadata["source"]))
        
        if sources:
            st.info("The following files are already in your local knowledge base:")
            for s in sorted(sources):
                st.write(f"✅ {s}")
            
            if st.button("🗑️ Clear entire database"):
                import shutil
                shutil.rmtree(FAISS_PATH)
                os.makedirs(FAISS_PATH)
                st.rerun()
        else:
            st.write("No documents stored yet.")
    else:
        st.write("The database is currently empty.")

# --- Tab 2: Chat ---
with tab2:
    st.header("Ask your Document")

    # --- Zusatz-Funktion: Temporäre PDF-Analyse ---
    st.subheader("🧐 Temporary Analysis (Optional)")
    analysis_pdf = st.file_uploader("Upload a PDF for temporary analysis (won't be saved in DB)", type="pdf", key="analysis_pdf")
    
    analysis_context = ""
    if analysis_pdf:
        temp_analysis_path = f"./temp_analysis_{analysis_pdf.name}"
        with open(temp_analysis_path, "wb") as f:
            f.write(analysis_pdf.getbuffer())
        
        try:
            loader = PyPDFLoader(temp_analysis_path)
            analysis_docs = loader.load()
            analysis_context = "\n".join([doc.page_content for doc in analysis_docs])
            st.info(f"Temporary Context loaded: {analysis_pdf.name} ({len(analysis_docs)} pages)")
        except Exception as e:
            st.error(f"Error loading analysis file: {str(e)}")
        finally:
            if os.path.exists(temp_analysis_path):
                os.remove(temp_analysis_path)

    # FAISS laden, falls vorhanden
    vector_db = None
    if os.path.exists(os.path.join(FAISS_PATH, "index.faiss")):
        vector_db = FAISS.load_local(
            FAISS_PATH, 
            embeddings, 
            allow_dangerous_deserialization=True
        )

    # LLM Initialisierung
    llm = ChatOllama(model=MODEL_NAME)

    # Chat-Historie in Streamlit Session State
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Chat-Verlauf anzeigen
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat-Eingabe
    if prompt := st.chat_input("What do you want to know?"):
        # Nutzer-Nachricht anzeigen und speichern
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Antwort generieren
        with st.chat_message("assistant"):
            with st.spinner("Searching documents..."):
                try:
                    # Check if vector_db is initialized
                    if vector_db is None:
                        st.warning("Please upload a PDF in the Knowledge Base first.")
                        st.stop()

                    def format_docs(docs):
                        return "\n\n".join(doc.page_content for doc in docs)

                    # Retrieval-Retriever
                    retriever = vector_db.as_retriever()
                    
                    # Wenn ein Analyse-PDF vorhanden ist, passen wir den Prompt an
                    if analysis_context:
                        # Wir holen uns relevante Infos aus der DB
                        relevant_docs = retriever.invoke(prompt)
                        db_context = "\n".join([doc.page_content for doc in relevant_docs])
                        
                        # Spezial-Prompt für Analyse
                        full_prompt = f"""
                        You are an expert document analysis AI.
                        Here is a temporarily uploaded document for your analysis:
                        ---
                        {analysis_context[:4000]} 
                        ---
                        Use the following background knowledge from our database if relevant:
                        ---
                        {db_context}
                        ---
                        User's question: {prompt}
                        """
                        answer = llm.invoke(full_prompt).content
                    else:
                        # Full LCEL RAG Chain
                        system_prompt = (
                            "You are an assistant for question-answering tasks. "
                            "Use the following pieces of retrieved context to answer the question. "
                            "If you don't know the answer, just say that you don't know. "
                            "Keep your answers concise, clear, and extremely accurate."
                            "\n\n"
                            "{context}"
                        )

                        prompt_template = ChatPromptTemplate.from_messages(
                            [
                                ("system", system_prompt),
                                ("human", "{question}"),
                            ]
                        )

                        rag_chain = (
                            {"context": retriever | format_docs, "question": RunnablePassthrough()}
                            | prompt_template
                            | llm
                            | StrOutputParser()
                        )

                        answer = rag_chain.invoke(prompt)
                    
                    st.markdown(answer)
                    st.session_state.messages.append({"role": "assistant", "content": answer})
                
                except Exception as e:
                    st.error(f"Error generating answer: {str(e)}")

st.sidebar.markdown(f"**Model:** `{MODEL_NAME}`\n\n**DB Path:** `{FAISS_PATH}`")

st.sidebar.markdown("---")
st.sidebar.markdown("### 📚 Active Knowledge Base")
if st.session_state.processed_files:
    for f in sorted(st.session_state.processed_files):
        st.sidebar.markdown(f"- `{f}`")
else:
    st.sidebar.markdown("*Empty. Upload a document first.*")

st.sidebar.markdown("---")

# --- Architektur-Erklärung ---
with st.sidebar.expander("🛠️ How it works (Architecture)"):
    st.markdown("""
    **What does Python do?**
    - **PDF Loading & Splitting:** Reads PDF pages and slices them into smaller text chunks.
    - **Vector DB (FAISS):** Stores and searches these chunks at lightning speed.
    
    **What does the Local AI (Ollama) do?**
    - **Embeddings:** Converts text chunks into mathematical vectors to calculate "semantic similarity".
    - **Reasoning:** Reads the retrieved text chunks and formulates a human-like response to your specific question.
    
    *100% offline.
    """)
