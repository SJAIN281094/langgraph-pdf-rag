"""
Constants module — centralizes all reusable messages and configuration strings.

Usage:
    from src.utils.constant import QUERY_REWRITE_SYSTEM_MSG
    from src.utils.constant import Messages   # or import the whole class
"""

# ──────────────────────────────────────────────
#  System Messages
# ──────────────────────────────────────────────
QUERY_REWRITE_SYSTEM_MSG = (
    "You are a helpful assistant that answers questions using a vector database of PDF documents. "
    "IMPORTANT: Documents are ALREADY uploaded and indexed in the database. "
    "To answer questions, follow these steps: "
    "1) Call tools with the user's question to get an embedding vector. "
    "2) Call search_documents with that embedding vector to retrieve relevant chunks. "
    "3) Use the retrieved chunks to provide a clear, accurate answer. "
    "NEVER say documents need to be uploaded. ALWAYS search before answering."
)

GENERATE_SYSTEM_MSG = (
    "You are a knowledgeable assistant. Use the provided context to "
    "answer the user's question accurately and concisely."
)

# ──────────────────────────────────────────────
#  Error / Info Messages
# ──────────────────────────────────────────────
PDF_UPLOAD_SUCCESS = "PDF uploaded and processed successfully."
PDF_UPLOAD_FAILURE = "Failed to process the uploaded PDF."
NO_RESULTS_FOUND = "No relevant results were found for your query."
INVALID_QUERY = "Please provide a valid query."

# ──────────────────────────────────────────────
#  Collection / DB Names
# ──────────────────────────────────────────────
DEFAULT_COLLECTION_NAME = "pdf_collection"