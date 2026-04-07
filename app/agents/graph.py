from langgraph.graph import StateGraph, START, END
from app.agents.nodes import read_email, classify_intent, search_manual, escalate_to_human, write_reply
from app.agents.state import AgentState

agent_builder = StateGraph(AgentState)

agent_builder.add_node('read_email', read_email)
agent_builder.add_node('classify_intent', classify_intent)
agent_builder.add_node('search_manual', search_manual)
agent_builder.add_node('escalate_to_human', escalate_to_human)
agent_builder.add_node('write_reply', write_reply)

agent_builder.add_edge(START, 'read_email')
agent_builder.add_edge('read_email', 'classify_intent')


def route_email(state: AgentState):
    if state['next_step'] == 'escalate_to_human':
        return 'escalate_to_human'
    else :
        return 'search_manual'



agent_builder.add_conditional_edges('classify_intent', route_email, ['escalate_to_human', 'search_manual'])


agent_builder.add_edge('escalate_to_human', END)
agent_builder.add_edge('search_manual', 'write_reply')
agent_builder.add_edge('write_reply', END)