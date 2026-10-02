# app.py
# Main Streamlit Application - AskEdu
# AI Chatbot for Student Learning Using RAG and LLMs
# Author: U Vamshi | Roll No: 23515-CS-012
# Avanthi Institute of Engineering & Technology (ASRA)

import streamlit as st
from document_processor import DocumentProcessor
from embedding_engine import EmbeddingEngine
from rag_pipeline import RAGPipeline
from tech_advisor import TechAdvisor

# -------------------------------------------------------
# Page Configuration
# -------------------------------------------------------
st.set_page_config(
    page_title="AskEdu — AI Study Companion",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------------------------------------
# Custom CSS Styling
# -------------------------------------------------------
st.markdown("""
<style>
    /* Main header */
    .main-header {
        background: linear-gradient(135deg, #1e3a5f, #2e6da4);
        padding: 20px 30px;
        border-radius: 12px;
        margin-bottom: 20px;
        color: white;
    }
    .main-header h1 {
        color: white;
        margin: 0;
        font-size: 2rem;
    }
    .main-header p {
        color: #cce4ff;
        margin: 5px 0 0 0;
        font-size: 1rem;
    }

    /* Chat message styling */
    .stChatMessage {
        border-radius: 10px;
        margin-bottom: 8px;
    }

    /* Info boxes */
    .info-box {
        background: #e8f4f8;
        border-left: 4px solid #2e6da4;
        padding: 10px 15px;
        border-radius: 5px;
        margin: 10px 0;
    }

    /* Tech badge */
    .tech-badge {
        background: #f0fff4;
        border-left: 4px solid #28a745;
        padding: 10px 15px;
        border-radius: 5px;
        margin: 10px 0;
    }

    /* Source box */
    .source-box {
        background: #fff8e1;
        border-left: 4px solid #ffc107;
        padding: 8px 12px;
        border-radius: 5px;
        font-size: 0.85rem;
        margin-top: 5px;
    }

    /* Sidebar styling */
    .sidebar-info {
        background: #f0f4f8;
        padding: 10px;
        border-radius: 8px;
        font-size: 0.85rem;
        margin-top: 10px;
    }
</style>
""", unsafe_allow_html=True)


# -------------------------------------------------------
# Initialize Session State
# -------------------------------------------------------
def init_session_state():
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    if "pipeline_ready" not in st.session_state:
        st.session_state.pipeline_ready = False
    if "rag_pipeline" not in st.session_state:
        st.session_state.rag_pipeline = None
    if "tech_advisor" not in st.session_state:
        st.session_state.tech_advisor = TechAdvisor()
    if "doc_info" not in st.session_state:
        st.session_state.doc_info = None


init_session_state()


# -------------------------------------------------------
# Header
# -------------------------------------------------------
st.markdown("""
<div class="main-header">
    <h1>🎓 AskEdu</h1>
    <p>AI Study Companion — Upload your notes and ask questions, explained like a teacher!</p>
</div>
""", unsafe_allow_html=True)


# -------------------------------------------------------
# Sidebar — Document Upload + Info
# -------------------------------------------------------
with st.sidebar:
    st.markdown("## 📚 Your Study Notes")
    st.markdown("---")

    uploaded_file = st.file_uploader(
        "Upload PDF Notes",
        type=["pdf"],
        help="Upload your study notes, textbook chapters, or any PDF"
    )

    # Process uploaded file
    if uploaded_file is not None:
        # Check if this is a new file
        if st.session_state.doc_info != uploaded_file.name:
            with st.spinner("⚙️ Processing your notes... (1-2 minutes)"):
                try:
                    # Step 1: Extract text and chunks
                    processor = DocumentProcessor()
                    chunks, page_count = processor.process_document(uploaded_file)

                    # Step 2: Generate embeddings and store
                    engine = EmbeddingEngine()
                    engine.store_chunks(chunks)

                    # Step 3: Get retriever
                    retriever = engine.get_retriever(k=3)

                    # Step 4: Build RAG pipeline
                    st.session_state.rag_pipeline = RAGPipeline(retriever)
                    st.session_state.pipeline_ready = True
                    st.session_state.doc_info = uploaded_file.name

                    st.success(f"""
                    ✅ Notes processed successfully!
                    - 📄 Pages: {page_count}
                    - 🔢 Text chunks: {len(chunks)}
                    - 🤖 AI ready to answer!
                    """)

                except Exception as e:
                    st.error(f"❌ Error processing file: {str(e)}")
                    st.session_state.pipeline_ready = False

        else:
            st.success(f"✅ **{uploaded_file.name}** is loaded and ready!")

    # Show current status
    st.markdown("---")
    st.markdown("### 📊 Status")
    if st.session_state.pipeline_ready:
        st.markdown(f"""
        <div class="sidebar-info">
        🟢 <b>AI Ready</b><br>
        📄 File: {st.session_state.doc_info}<br>
        💬 Questions asked: {len([m for m in st.session_state.chat_history if m['role'] == 'user'])}
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="sidebar-info">
        🔴 <b>No notes uploaded</b><br>
        Upload a PDF to get started!
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # Tips section
    st.markdown("### 💡 What You Can Ask")
    st.markdown("""
    **From your notes:**
    - *Explain chapter 2 topic*
    - *What is [concept]?*
    - *Summarize this topic*

    **Tech advice:**
    - *What tech stack for web app?*
    - *Python vs Java for beginners?*
    - *How to start learning React?*
    """)

    st.markdown("---")

    # Clear button
    if st.button("🗑️ Clear Chat History", use_container_width=True):
        st.session_state.chat_history = []
        st.rerun()

    # New document button
    if st.button("📄 Upload New Document", use_container_width=True):
        st.session_state.chat_history = []
        st.session_state.pipeline_ready = False
        st.session_state.rag_pipeline = None
        st.session_state.doc_info = None
        st.rerun()

    st.markdown("---")
    st.markdown("""
    <div style="font-size:0.75rem; color:#888; text-align:center;">
    AskEdu v1.0 | Built by U Vamshi<br>
    Avanthi Institute of Engineering<br>
    & Technology (ASRA)
    </div>
    """, unsafe_allow_html=True)


# -------------------------------------------------------
# Main Chat Area
# -------------------------------------------------------

# Show welcome message if no chat history
if not st.session_state.chat_history:
    if not st.session_state.pipeline_ready:
        st.markdown("""
        <div class="info-box">
        <h3>👋 Welcome to AskEdu!</h3>
        <p>To get started:</p>
        <ol>
            <li>📄 <b>Upload your PDF notes</b> using the sidebar on the left</li>
            <li>⏳ Wait for processing (takes about 1-2 minutes)</li>
            <li>💬 <b>Ask any question</b> from your notes!</li>
        </ol>
        <p>You can also ask <b>tech stack questions</b> without uploading any notes!</p>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="info-box">
        <h3>✅ Your notes are ready!</h3>
        <p>Go ahead and ask any question. I'll explain it like a teacher!</p>
        </div>
        """, unsafe_allow_html=True)

# Display chat history
for message in st.session_state.chat_history:
    with st.chat_message(message["role"],
                         avatar="🧑‍🎓" if message["role"] == "user" else "🎓"):
        st.markdown(message["content"])

        # Show source indicator for assistant messages
        if message["role"] == "assistant" and message.get("source_type"):
            if message["source_type"] == "rag":
                st.markdown("""
                <div class="source-box">
                📄 <b>Source:</b> Your uploaded notes
                </div>
                """, unsafe_allow_html=True)
            elif message["source_type"] == "tech":
                st.markdown("""
                <div class="source-box">
                💻 <b>Source:</b> Tech Stack Advisory Module
                </div>
                """, unsafe_allow_html=True)


# -------------------------------------------------------
# Chat Input
# -------------------------------------------------------
if prompt := st.chat_input("Ask anything from your notes... or ask about tech stacks!"):

    # Add user message to history
    st.session_state.chat_history.append({
        "role": "user",
        "content": prompt
    })

    # Display user message
    with st.chat_message("user", avatar="🧑‍🎓"):
        st.markdown(prompt)

    # Generate response
    with st.chat_message("assistant", avatar="🎓"):

        # Check if it's a tech question
        tech_advisor = st.session_state.tech_advisor
        is_tech = tech_advisor.is_tech_question(prompt)

        if is_tech:
            # Route to tech advisor
            with st.spinner("🔍 Getting tech advice..."):
                response = tech_advisor.get_advice(prompt)
                source_type = "tech"

            st.markdown(response)
            st.markdown("""
            <div class="source-box">
            💻 <b>Source:</b> Tech Stack Advisory Module
            </div>
            """, unsafe_allow_html=True)

        elif st.session_state.pipeline_ready:
            # Route to RAG pipeline
            with st.spinner("🔍 Searching your notes and generating explanation..."):
                result = st.session_state.rag_pipeline.answer(prompt)
                response = result["answer"]
                source_type = "rag"

            st.markdown(response)
            st.markdown("""
            <div class="source-box">
            📄 <b>Source:</b> Your uploaded notes
            </div>
            """, unsafe_allow_html=True)

        else:
            # No notes uploaded and not a tech question
            response = """
👋 I'd love to help! Here's what you can do:

**Option 1 — Answer from your notes:**
Upload your PDF notes using the sidebar on the left, then ask your question again!

**Option 2 — Ask a tech question:**
I can also help with technology questions like:
- *"What tech stack should I use for my project?"*
- *"Explain Python vs Java for beginners"*
- *"How do I start learning web development?"*

What would you like to do? 😊
            """
            source_type = "none"
            st.markdown(response)

    # Save assistant response to history
    st.session_state.chat_history.append({
        "role": "assistant",
        "content": response,
        "source_type": source_type
    })
