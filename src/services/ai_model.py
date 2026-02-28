import os
from dotenv import load_dotenv
from langchain_ollama import OllamaEmbeddings, ChatOllama

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_API_URL = os.getenv("OPENAI_API_URL")

class AIModel:
    def __init__(self):
        self.client = ChatOllama(model="qwen2.5:7b")
        self.embeddings = OllamaEmbeddings(model="qwen3-embedding")

    def get_embedding(self, text: str) -> list[float]:
        """Generate an embedding vector for the given text query to search the vector database."""
        response = self.embeddings.embed_query(text)
        return response

    def generate_response(self, query, context_chunks):
        context_text = "\n\n".join(context_chunks)
        prompt = f"""
            Use the following context to answer the question.
            If the answer is not in the context, say so.
            
            Context:
            {context_text}

            Question: {query}

            Answer:
        """
        response = self.client.invoke(prompt)
        return response.content