# tech_advisor.py
# Technology stack advisory module for students
# AskEdu - AI Chatbot for Student Learning
# Author: U Vamshi | Roll No: 23515-CS-012

from langchain_google_genai import ChatGoogleGenerativeAI
import os
from dotenv import load_dotenv

load_dotenv()

# Keywords that trigger tech advisor mode
TECH_KEYWORDS = [
    "tech stack", "technology", "framework", "language for",
    "what should i use", "which language", "which framework",
    "best tool", "recommend", "suggest", "for beginners",
    "learn first", "start with", "web development", "mobile app",
    "machine learning", "data science", "backend", "frontend",
    "database", "api", "react", "django", "flask", "node",
    "python vs", "java vs", "difference between", "compare"
]

TECH_ADVISOR_PROMPT = """You are a friendly senior developer and mentor helping 
a diploma Computer Science student in India choose the right technology.

The student asked: {question}

Please give a helpful, beginner-friendly answer that includes:

1. DIRECT ANSWER: What technology/stack you recommend and why
2. WHY IT'S GOOD FOR BEGINNERS: Explain in simple terms
3. LEARNING PATH: Simple steps to get started (3-5 steps)
4. FREE RESOURCES: Mention 2-3 free learning resources
5. EXAMPLE USE CASE: A simple real-world example

Keep the language very simple. Remember this is a diploma student 
who may be new to programming. Be encouraging and positive!"""


class TechAdvisor:
    """
    Technology stack advisory module.
    Detects tech-related questions and provides
    beginner-friendly technology recommendations.
    """

    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-1.5-flash",
            google_api_key=os.getenv("GEMINI_API_KEY"),
            temperature=0.4,
            convert_system_message_to_human=True
        )

    def is_tech_question(self, question: str) -> bool:
        """
        Check if the question is about technology/stack.

        Args:
            question: Student's question

        Returns:
            bool: True if tech-related question
        """
        question_lower = question.lower()
        return any(keyword in question_lower for keyword in TECH_KEYWORDS)

    def get_advice(self, question: str) -> str:
        """
        Get technology advice for a student question.

        Args:
            question: Student's tech question

        Returns:
            str: Beginner-friendly tech recommendation
        """
        try:
            prompt = TECH_ADVISOR_PROMPT.format(question=question)
            response = self.llm.predict(prompt)
            return response
        except Exception as e:
            return f"Sorry, couldn't get tech advice right now. Error: {str(e)}"
