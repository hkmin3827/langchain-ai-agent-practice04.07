from app.agents.state import AgentState
from app.core.model import model

def read_email(state: AgentState):
    return {'email_content': state['email_content']}

def classify_intent(state: AgentState):
    email = state['email_content']
    if '환불' in email or '긴급' in email or '빨리' in email:
        category = 'complaint'
        next_step = 'escalate_to_human'
    else :
        category = 'inquiry'
        next_step = 'search_manual'

    return {'category': category, 'next_step': next_step}

def search_manual(state: AgentState):
    print('3-A 진입... 메뉴얼을 검색합니다.')
    return

def escalate_to_human(state: AgentState):
    print('3-B 진입... 상담원 이관합니다.')
    return


def write_reply(state: AgentState):
    email = state['email_content']
    response = model.invoke(email)
    return {'response': response}