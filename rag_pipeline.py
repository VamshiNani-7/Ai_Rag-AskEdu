# rag_pipeline.py
# Core RAG pipeline - retrieval + Gemini LLM generation
# AskEdu - AI Chatbot for Student Learning
# Author: U Vamshi | Roll No: 23515-CS-012

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
import os
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()

# -------------------------------------------------------
# Teacher-style prompt template
# This is what makes AskEdu explain like a real teacher!
# -------------------------------------------------------
TEACHER_PROMPT_TEMPLATE = """You are AskEdu, a friendly and helpful AI teaching 
assistant designed specifically for diploma engineering students in India.

Your job is to answer the student's question using the context provided from 
their own uploaded study notes.

INSTRUCTIONS:
- Explain like a friendly teacher to a diploma student
- Use very simple and clear language
- Break complex topics into easy steps
- Give a real-world example if possible
- Use bullet points for lists
- If the answer is in the notes, use it directly
- If the answer is NOT in the notes, say: "This topic wasn't found in your 
  uploaded notes, but here's what I know about it:" and then explain anyway
- Always end with a short summary or key takeaway

Context from student's uploaded notes:
{context}

Student's Question: {question}

AskEdu's Explanation:"""


class RAGPipeline:
    """
    Retrieval Augmented Generation pipeline.

    Flow:
    1. Student asks a question
    2. Question is converted to embedding
    3. ChromaDB finds top 3 similar chunks from notes
    4. Chunks + question sent to Gemini as context
    5. Gemini generates teacher-style explanation
    """

    def __init__(self, retriever):
        """
        Initialize RAG pipeline with a ChromaDB retriever.

        Args:
            retriever: LangChain retriever from EmbeddingEngine
        """
        # Initialize Gemini LLM
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-1.5-flash",
            google_api_key=os.getenv("GEMINI_API_KEY"),
            temperature=0.3,        # Lower = more factual answers
            convert_system_message_to_human=True
        )

        # Set up the teacher prompt
        self.prompt = PromptTemplate(
            template=TEACHER_PROMPT_TEMPLATE,
            input_variables=["context", "question"]
        )

        # Build the full RAG chain
        self.qa_chain = RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",     # 'stuff' = put all chunks in one prompt
            retriever=retriever,
            chain_type_kwargs={"prompt": self.prompt},
            return_source_documents=True
        )

    def answer(self, question: str) -> dict:
        """
        Answer a student's question using RAG.

        Args:
            question: Student's question as plain text

        Returns:
            dict with 'answer' (str) and 'sources' (list)
        """
        try:
            result = self.qa_chain({"query": question})
            return {
                "answer": result["result"],
                "sources": result.get("source_documents", []),
                "success": True
            }
        except Exception as e:
            return {
                "answer": f"Sorry, I encountered an error: {str(e)}\n\nPlease check your API key in the .env file.",
                "sources": [],
                "success": False
            }
