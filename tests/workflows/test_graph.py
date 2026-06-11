from laptop_shopping_agent.workflows.graph import build_graph


def test_initial_graph_preserves_user_message() -> None:
    graph = build_graph()

    result = graph.invoke({"messages": [{"role": "user", "content": "hello"}]})

    assert result["messages"][-1].content == "hello"

