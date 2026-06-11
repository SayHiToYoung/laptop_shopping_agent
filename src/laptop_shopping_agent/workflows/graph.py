from langgraph.graph import END, START, StateGraph
from langgraph.graph.state import CompiledStateGraph

from laptop_shopping_agent.workflows.state import ShoppingState


def preserve_state(state: ShoppingState) -> ShoppingState:
    return state


def build_graph() -> CompiledStateGraph[ShoppingState, None, ShoppingState, ShoppingState]:
    builder = StateGraph(ShoppingState)
    builder.add_node("preserve_state", preserve_state)
    builder.add_edge(START, "preserve_state")
    builder.add_edge("preserve_state", END)
    return builder.compile()


graph = build_graph()
