# document_processor.py
# Handles PDF loading, text extraction, and chunking
# AskEdu - AI Chatbot for Student Learning
# Author: U Vamshi | Roll No: 23515-CS-012

import fitz  # PyMuPDF
from langchain.text_splitter import RecursiveCharacterTextSplitter


class DocumentProcessor:
    """
    Handles all PDF document processing operations.
    Extracts text from PDFs and splits into manageable chunks
    for the RAG pipeline.
    """

    def __init__(self):
        # Split text into 500 char chunks with 50 char overlap
        # Overlap ensures context is not lost at boundaries
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50,
            separators=["\n\n", "\n", ".", " ", ""]
        )

    def extract_text_from_pdf(self, pdf_file) -> str:
        """
        Extract all text from an uploaded PDF file.

        Args:
            pdf_file: Streamlit uploaded file object

        Returns:
            str: Full extracted text from all pages
        """
        try:
            # Open PDF from bytes stream
            doc = fitz.open(stream=pdf_file.read(), filetype="pdf")
            full_text = ""

            for page_num in range(len(doc)):
                page = doc.load_page(page_num)
                full_text += page.get_text("text")

            doc.close()

            if not full_text.strip():
                return None

            return full_text

        except Exception as e:
            raise Exception(f"Error reading PDF: {str(e)}")

    def create_chunks(self, text: str) -> list:
        """
        Split extracted text into overlapping chunks.

        Args:
            text: Full document text

        Returns:
            list: List of text chunks
        """
        chunks = self.text_splitter.split_text(text)
        # Filter out very short chunks (less than 30 chars)
        chunks = [c for c in chunks if len(c.strip()) > 30]
        return chunks

    def process_document(self, pdf_file) -> tuple:
        """
        Full pipeline: PDF -> text -> chunks.

        Args:
            pdf_file: Streamlit uploaded file object

        Returns:
            tuple: (chunks list, page_count)
        """
        # Get page count first
        pdf_file.seek(0)
        doc = fitz.open(stream=pdf_file.read(), filetype="pdf")
        page_count = len(doc)
        doc.close()

        # Reset file pointer and extract text
        pdf_file.seek(0)
        text = self.extract_text_from_pdf(pdf_file)

        if not text:
            raise Exception("No text found in PDF. Make sure it's not a scanned image.")

        chunks = self.create_chunks(text)
        return chunks, page_count
