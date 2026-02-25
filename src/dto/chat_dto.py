from pydantic import BaseModel


class ChatRequest(BaseModel):
    sessionid: str
    message: str
