import os
from dotenv import load_dotenv
from pymilvus import MilvusClient

load_dotenv()

MILVUS_URI = os.getenv("MILVUS_URI", "http://localhost:19530")
MILVUS_TOKEN = os.getenv("MILVUS_TOKEN", "")
MILVUS_DB_NAME = os.getenv("MILVUS_DB_NAME", "default")
COLLECTION_NAME = os.getenv("MILVUS_COLLECTION_NAME", "pdf_chunks")
EMBEDDING_DIM = int(os.getenv("MILVUS_EMBEDDING_DIM", "1536"))


class VectorDB:
    def __init__(self):
        self.client = MilvusClient(
            uri=MILVUS_URI,
            token=MILVUS_TOKEN,
            db_name=MILVUS_DB_NAME,
        )
        self._ensure_collection()

    def _ensure_collection(self):
        """Create the collection if it doesn't already exist."""
        if not self.client.has_collection(COLLECTION_NAME):
            self.client.create_collection(
                collection_name=COLLECTION_NAME,
                dimension=EMBEDDING_DIM,
            )

    def add_chunks(self, chunks, embeddings):
        """
        Insert text chunks and their embedding vectors into Milvus.

        Args:
            chunks: List of text strings.
            embeddings: List of embedding vectors (each a list of floats),
                        one per chunk, with length == EMBEDDING_DIM.
        """
        data = [
            {"id": i, "vector": embeddings[i], "text": chunks[i]}
            for i in range(len(chunks))
        ]
        self.client.insert(collection_name=COLLECTION_NAME, data=data)

    def query(self, query_embedding, top_k=5):
        """
        Search for the most similar chunks given a query embedding.

        Args:
            query_embedding: A single embedding vector (list of floats).
            top_k: Number of results to return.

        Returns:
            List of dicts with 'id', 'distance', and 'text' for each match.
        """
        results = self.client.search(
            collection_name=COLLECTION_NAME,
            data=[query_embedding],
            limit=top_k,
            output_fields=["text"],
        )
        return results[0]

    def drop_collection(self):
        """Drop the collection (useful for cleanup/reset)."""
        self.client.drop_collection(COLLECTION_NAME)