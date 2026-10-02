# embedding_engine.py
# Handles vector embedding generation and ChromaDB storage
# AskEdu - AI Chatbot for Student Learning
# Author: U Vamshi | Roll No: 23515-CS-012

from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
import os
import shutil


class EmbeddingEngine:
    """
    Converts text chunks into vector embeddings and manages
    ChromaDB vector database for semantic similarity search.

    Uses HuggingFace all-MiniLM-L6-v2 model which:
    - Runs on CPU (no GPU needed)
    - Produces 384-dimensional embeddings
    - Has excellent semantic understanding
    """

    def __init__(self):
        self.collection_name = "askedu_notes"
        self.persist_dir = "./chroma_db"

        # Load embedding model (downloads once, cached locally)
        print("Loading embedding model...")
        self.embedding_model = HuggingFaceEmbeddings(
            model_name="all-MiniLM-L6-v2",
            model_kwargs={"device": "cpu"},
            encode_kwargs={"normalize_embeddings": True}
        )
        print("Embedding model loaded!")

    def clear_existing_data(self):
        """
        Clear any previously stored embeddings.
        Called when a new document is uploaded.
        """
        if os.path.exists(self.persist_dir):
            shutil.rmtree(self.persist_dir)

    def store_chunks(self, chunks: list):
        """
        Convert text chunks to embeddings and store in ChromaDB.

        Args:
            chunks: List of text chunks from DocumentProcessor

        Returns:
            Chroma vector store object
        """
        # Clear old data before storing new document
        self.clear_existing_data()

        # Create vector store from chunks
        vector_store = Chroma.from_texts(
            texts=chunks,
            embedding=self.embedding_model,
            collection_name=self.collection_name,
            persist_directory=self.persist_dir
        )

        # Save to disk for persistence
        vector_store.persist()
        return vector_store

    def get_retriever(self, k: int = 3):
        """
        Get a retriever that finds top-k similar chunks for a query.

        Args:
            k: Number of similar chunks to retrieve (default: 3)

        Returns:
            LangChain retriever object
        """
        vector_store = Chroma(
            collection_name=self.collection_name,
            embedding_function=self.embedding_model,
            persist_directory=self.persist_dir
        )

        return vector_store.as_retriever(
            search_type="similarity",
            search_kwargs={"k": k}
        )
