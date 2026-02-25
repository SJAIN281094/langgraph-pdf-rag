import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_API_URL = os.getenv("OPENAI_API_URL")

class AIModel:
    def __init__(self):
        self.client = OpenAI(api_key=OPENAI_API_KEY, base_url=OPENAI_API_URL)

    def get_embedding(self, text):
        """
        Generate an embedding vector for a piece of text.

        Args:
            text: String to embed.

        Returns:
            List of floats representing the embedding vector.
        """
        response = self.client.embeddings.create(
            input=text,
            model="qwen3-embedding",
        )
        return response.data[0].embedding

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
        response = self.client.chat.completions.create(
            model="qwen2.5:7b",  
            messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message.content