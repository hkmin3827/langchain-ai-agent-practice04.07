from typing_extensions import TypedDict

class AgentState(TypedDict):
    email_content: str
    category: str
    next_step: str
    response: str