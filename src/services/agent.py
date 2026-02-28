from src.services.ai_model import AIModel
from src.services.vector_db import VectorDB
from src.services.workflow import WorkflowService

class AgentService:
    def __init__(self):
        self.ai_model = AIModel()
        self.vector_db = VectorDB()
        self.workflow = WorkflowService()

    def ask(self, query):
        query_embedding = self.ai_model.get_embedding(query)
        results = self.vector_db.query(query_embedding)
        context_chunks = [hit["entity"]["text"] for hit in results]
        response = self.ai_model.generate_response(query, context_chunks)
        return response

    def ask_with_workflow(self, query):
        return self.workflow.ask(query)