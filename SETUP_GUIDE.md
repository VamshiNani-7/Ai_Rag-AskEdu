# 🛠️ AskEdu — Complete Setup Guide for Windows

Step-by-step guide to run AskEdu on your Windows laptop.

---

## ✅ Prerequisites Checklist

Before starting, make sure you have:
- [ ] Python 3.9 or above installed
- [ ] Google Gemini API key (free from https://ai.google.dev/)
- [ ] Internet connection
- [ ] VS Code or any text editor

---

## 📁 Step 1: Project Folder Setup

Open **Command Prompt** (`Win + R` → type `cmd` → Enter):

```bash
# Create your project folder
mkdir AskEdu
cd AskEdu
```

Copy all these files into the AskEdu folder:
- `app.py`
- `document_processor.py`
- `embedding_engine.py`
- `rag_pipeline.py`
- `tech_advisor.py`
- `requirements.txt`
- `.env`

---

## 🐍 Step 2: Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate it (Windows)
venv\Scripts\activate
```

You should see **(venv)** at the start of your command line.

---

## 📦 Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

⏳ This will take **3-10 minutes** depending on your internet speed.  
Let it finish completely. You'll see "Successfully installed..." at the end.

---

## 🔑 Step 4: Add Your Gemini API Key

1. Open the `.env` file in any text editor (Notepad is fine)
2. Replace `your_gemini_api_key_here` with your actual API key:

```
GEMINI_API_KEY=AIzaSyXXXXXXXXXXXXXXXXXXXXX
```

3. Save the file

### How to get a FREE Gemini API Key:
1. Go to https://ai.google.dev/
2. Click "Get API key in Google AI Studio"
3. Sign in with your Google account
4. Click "Create API key"
5. Copy the key and paste in `.env` file

---

## 🚀 Step 5: Run the App

```bash
streamlit run app.py
```

Your browser will automatically open at:  
**http://localhost:8501**

If browser doesn't open, copy that URL and paste in Chrome/Firefox.

---

## 🎯 Step 6: Using AskEdu

1. **Upload PDF** — Click "Upload PDF Notes" in the left sidebar
2. **Wait** — Processing takes 30-60 seconds
3. **Ask questions** — Type in the chat box at the bottom
4. **Get explanations** — AskEdu explains like a teacher!

---

## ❗ Common Errors and Fixes

### Error: "ModuleNotFoundError"
```bash
# Make sure virtual environment is activated
venv\Scripts\activate
# Then install again
pip install -r requirements.txt
```

### Error: "Invalid API key"
- Open `.env` file
- Make sure there are NO spaces around the `=` sign
- Correct: `GEMINI_API_KEY=AIzaSyXXX`
- Wrong: `GEMINI_API_KEY = AIzaSyXXX`

### Error: "No text found in PDF"
- Your PDF might be a scanned image
- Try a different PDF that has actual selectable text

### Error: "ChromaDB error"
```bash
# Delete the chroma_db folder and try again
rmdir /s chroma_db
```

### App running slow?
- This is normal on first run (downloading embedding model ~90MB)
- Second run will be much faster

---

## 📂 Final Folder Structure

After setup, your folder should look like:

```
AskEdu/
│
├── venv/                   ← Virtual environment (auto-created)
├── chroma_db/              ← Vector database (auto-created)
│
├── app.py                  ← Main application
├── document_processor.py   ← PDF processing
├── embedding_engine.py     ← Embeddings
├── rag_pipeline.py         ← RAG + Gemini
├── tech_advisor.py         ← Tech advice
│
├── .env                    ← Your API key (keep secret!)
├── requirements.txt        ← Dependencies
├── README.md               ← Project info
└── SETUP_GUIDE.md          ← This file
```

---

## 🔄 How to Run Again Next Time

```bash
# Open Command Prompt in AskEdu folder
cd AskEdu

# Activate virtual environment
venv\Scripts\activate

# Run the app
streamlit run app.py
```

---

## 📞 Need Help?

If something doesn't work, check:
1. Is `(venv)` showing in your command prompt?
2. Is your API key correctly saved in `.env`?
3. Do you have internet connection?

---

*AskEdu v1.0 | U Vamshi | 23515-CS-012 | Avanthi Institute*
