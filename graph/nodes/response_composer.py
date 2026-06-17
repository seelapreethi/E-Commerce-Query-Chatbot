from graph.state.agent_state import AgentState


def response_composer_node(
    state: AgentState
) -> AgentState:

    if not state.get("response"):

        state["response"] = (
            "Request processed."
        )

    return state