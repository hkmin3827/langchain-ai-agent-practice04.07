from app.agents.graph import agent_builder

agent = agent_builder.compile()

try:
    graph_image = agent.get_graph().draw_mermaid_png()
    with open("agent_graph.png", "wb") as f:
        f.write(graph_image)
    print("그래프가 agent_graph.png 파일로 저장되었습니다.")
except Exception as e:
    print(f"그래프 시각화 실패: {e}")
