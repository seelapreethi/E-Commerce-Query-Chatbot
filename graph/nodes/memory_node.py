from graph.state.agent_state import AgentState
from observability.tracer import create_trace


def memory_update_node(
    state: AgentState
) -> AgentState:

    context = state.get(
        "follow_up_context",
        {}
    )

    results = state.get(
        "db_query_results",
        {}
    )

    if "order_id" in results:
        context["order_id"] = (
            results["order_id"]
        )

    if "product_id" in results:
        context["product_id"] = (
            results["product_id"]
        )

    if "return_id" in results:
        context["return_id"] = (
            results["return_id"]
        )

    state["follow_up_context"] = context

    create_trace(
        "memory_update",
        state
    )

    return state