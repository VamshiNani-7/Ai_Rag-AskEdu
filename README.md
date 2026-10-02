<<<<<<< HEAD
# 🎓 AskEdu — AI Chatbot for Student Learning Using RAG and LLMs

> Upload your notes → Ask questions → Get explained like a teacher!

Built by **U Vamshi** | Roll No: 23515-CS-012  
Avanthi Institute of Engineering & Technology (ASRA)  
Diploma in Computer Science | 2024-2025

---

## 🚀 What is AskEdu?

AskEdu is an AI-powered study companion that:
- 📄 Reads your uploaded PDF notes
- 🤖 Answers your questions based on YOUR notes
- 👨‍🏫 Explains like a teacher — simple, clear, with examples
- 💻 Gives tech stack advice for student projects
- 🆓 Completely FREE to use

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.9+ | Core language |
| Streamlit | Web UI |
| LangChain | RAG pipeline |
| Google Gemini API | LLM (answer generation) |
| ChromaDB | Vector database |
| HuggingFace sentence-transformers | Text embeddings |
| PyMuPDF | PDF text extraction |

---

## 📁 Project Structure

```
AskEdu/
│
├── app.py                  # Main Streamlit application
├── document_processor.py   # PDF loading and chunking
├── embedding_engine.py     # Vector embeddings + ChromaDB
├── rag_pipeline.py         # RAG pipeline + Gemini LLM
├── tech_advisor.py         # Tech stack advisory module
├── .env                    # API keys (never share this!)
├── requirements.txt        # Python dependencies
├── README.md               # This file
└── chroma_db/              # Auto-created: vector storage
```

---

## ⚙️ Setup Instructions

### Step 1: Clone or Download the Project
```bash
# Create project folder
mkdir AskEdu
cd AskEdu
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv

# Activate on Windows
venv\Scripts\activate

# Activate on Mac/Linux
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Set Up API Key
Create a `.env` file in the project root:
```
GEMINI_API_KEY=your_gemini_api_key_here
```
Get your free API key at: https://ai.google.dev/

### Step 5: Run the App
```bash
streamlit run app.py
```

Open your browser at: **http://localhost:8501**

---

## 🎯 How to Use AskEdu

1. **Upload your PDF notes** using the sidebar
2. Wait for processing (usually 10-20 seconds)
3. **Type your question** in the chat box
4. Get a **teacher-style explanation** instantly!

### Example Questions You Can Ask:
- *"Explain what is a database in simple terms"*
- *"What is the OSI model?"*
- *"Summarize chapter 3 of my notes"*
- *"What tech stack should I use for a web project?"*
- *"Explain Python vs Java for beginners"*

---

## 📸 Screenshots

| Screen | Description |
|---|---|
| Home Screen | Clean chat interface with sidebar upload |
| After Upload | Success message with chunk count |
| Q&A | Teacher-style answer with context |
| Tech Advice | Technology recommendations |

---

## 🔮 Future Scope

- [ ] Voice input/output support
- [ ] Handwritten notes OCR
- [ ] Auto quiz generation from notes
- [ ] Multi-user shared knowledge base
- [ ] Mobile app version
- [ ] Offline mode with local LLM

---

## 📚 References

- Lewis et al. (2020) — RAG Paper
- LangChain Documentation — https://python.langchain.com
- Google Gemini API — https://ai.google.dev
- ChromaDB Docs — https://docs.trychroma.com
- Streamlit Docs — https://docs.streamlit.io

---

## 📝 License

This project is developed for academic purposes at  
Avanthi Institute of Engineering & Technology (ASRA).

---

*Made with ❤️ by U Vamshi for the love of learning*
=======
# Ai-Rag
>>>>>>> origin/main
