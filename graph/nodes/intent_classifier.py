from graph.state.agent_state import AgentState
from observability.tracer import create_trace


def classify_intent(message: str) -> str:

    text = message.lower()

    return_keywords = [
        "return",
        "refund",
        "replace",
        "exchange"
    ]

    recommendation_keywords = [
        "recommend",
        "suggest",
        "popular",
        "best"
    ]

    product_keywords = [
        "price",
        "stock",
        "available",
        "cost",
        "details"
    ]

    order_keywords = [
        "track",
        "tracking",
        "delivery",
        "shipment",
        "where is my order",
        "order status"
    ]

    if any(k in text for k in return_keywords):
        return "return_request"

    if any(k in text for k in recommendation_keywords):
        return "recommendation"

    if any(k in text for k in product_keywords):
        return "product_query"

    if any(k in text for k in order_keywords):
        return "order_status"

    if "order" in text:
        return "order_status"

    return "unknown"


def intent_classifier_node(
    state: AgentState
) -> AgentState:

    latest_message = state["messages"][-1]

    intent = classify_intent(
        latest_message
    )

    state["intent"] = intent

    previous = state.get(
        "last_intent",
        ""
    )

    if previous == intent:
        state["unresolved_count"] += 1
    else:
        state["unresolved_count"] = 1

    state["last_intent"] = intent

    if (
        state["unresolved_count"] >= 3
        and intent != "unknown"
    ):
        state["escalation_flag"] = True

    create_trace(
        "intent_classifier",
        state
    )

    return state