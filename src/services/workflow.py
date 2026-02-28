from langgraph.graph import END, START, StateGraph, MessagesState
from langgraph.prebuilt import ToolNode
from langchain_core.tools import tool
from langchain_core.messages import SystemMessage
from src.services.ai_model import AIModel
from src.services.vector_db import VectorDB
from src.utils.constant import QUERY_REWRITE_SYSTEM_MSG

# ─── Shared instances (created once, used by tools) ───
_ai_model = AIModel()
_vector_db = VectorDB()


# ─── Define tools as standalone @tool functions ───
# The LLM sees the docstring as the tool description and decides when to call each.

@tool
def search_documents(query: str) -> str:
    """
    Search the vector database for relevant information from uploaded PDF documents.
    Use this tool when the user asks a question that requires looking up information.
    Pass the user's question as the query. Returns relevant text chunks from PDFs.
    """
    # Embedding is an internal step — the LLM doesn't need to see the vector
    query_embedding = _ai_model.get_embedding(query)
    results = _vector_db.query(query_embedding)
    if not results:
        return "No relevant documents found in the database."
    chunks = [hit["entity"]["text"] for hit in results]
    return "\n\n---\n\n".join(chunks)


# ─── List of tools the LLM can use ───
tools = [search_documents]


class WorkflowService:
    def __init__(self):
        # Bind tools to the LLM — this tells the model what tools are available
        self.model = _ai_model.client.bind_tools(tools)

        # Build the graph using MessagesState (has a built-in `messages` list)
        workflow = StateGraph(MessagesState)

        # Two nodes: the "agent" (LLM) and the "tools" (executes tool calls)
        workflow.add_node("agent", self.agent)
        workflow.add_node("tools", ToolNode(tools))

        # Start at the agent
        workflow.add_edge(START, "agent")

        # After tool execution, always go back to the agent
        workflow.add_edge("tools", "agent")

        # After the agent responds, conditionally route:
        #   - If the LLM made tool_calls → go to "tools"
        #   - If no tool_calls (final answer) → go to END
        workflow.add_conditional_edges("agent", self.should_continue)

        self.workflow = workflow.compile()

    def should_continue(self, state: MessagesState):
        """Route based on whether the LLM wants to call a tool or give a final answer."""
        last_message = state["messages"][-1]
        # If the LLM's response contains tool_calls, execute them
        if last_message.tool_calls:
            return "tools"
        # Otherwise, the LLM has produced a final answer
        return END

    def agent(self, state: MessagesState):
        """The agent node — calls the LLM with the conversation history."""
        system_msg = SystemMessage(content=QUERY_REWRITE_SYSTEM_MSG)
        messages = [system_msg] + state["messages"]
        print("messages", messages)
        response = self.model.invoke(messages)
        print("Agent response type:", type(response).__name__)
        print("Tool calls:", response.tool_calls if response.tool_calls else "None")
        print("Content:", response.content[:200] if response.content else "Empty")
        return {"messages": [response]}

    def ask(self, query: str):
        """Entry point — sends a user query through the ReAct agent loop."""
        result = self.workflow.invoke({"messages": [("user", query)]})
        # The last message is the LLM's final answer
        final_message = result["messages"][-1]
        print("result", result)
        return final_message.content