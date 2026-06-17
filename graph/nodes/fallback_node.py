from graph.state.agent_state import AgentState
from observability.tracer import create_trace

def fallback_node(
    state: AgentState
) -> AgentState:

    state["active_sub_agent"] = "fallback"

    state["response"] = (
        "I am unable to fully resolve "
        "your request. "
        "I am escalating this conversation "
        "to a human support representative."
    )

    create_trace(
    "fallback",
    state
    )
    return state