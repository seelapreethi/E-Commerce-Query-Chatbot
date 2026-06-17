from langgraph.graph import StateGraph, END

from graph.state.agent_state import AgentState

from graph.nodes.intent_classifier import intent_classifier_node
from graph.nodes.memory_node import memory_update_node
from graph.nodes.response_composer import response_composer_node
from graph.nodes.fallback_node import fallback_node

from agents.order_status_agent import order_status_agent
from agents.product_query_agent import product_query_agent
from agents.returns_agent import returns_agent
from agents.recommendation_agent import recommendation_agent


def router(state: AgentState):

    if state.get("escalation_flag", False):
        return "fallback"

    intent = state.get("intent", "unknown")

    if intent == "order_status":
        return "order_status"

    elif intent == "product_query":
        return "product_query"

    elif intent == "return_request":
        return "returns"

    elif intent == "recommendation":
        return "recommendation"

    return "fallback"


builder = StateGraph(AgentState)

# Entry node
builder.add_node(
    "intent_classifier",
    intent_classifier_node
)

# Agent nodes
builder.add_node(
    "order_status",
    order_status_agent
)

builder.add_node(
    "product_query",
    product_query_agent
)

builder.add_node(
    "returns",
    returns_agent
)

builder.add_node(
    "recommendation",
    recommendation_agent
)

# Supporting nodes
builder.add_node(
    "response_composer",
    response_composer_node
)

builder.add_node(
    "memory_update",
    memory_update_node
)

builder.add_node(
    "fallback",
    fallback_node
)

# Start node
builder.set_entry_point(
    "intent_classifier"
)

# Router
builder.add_conditional_edges(
    "intent_classifier",
    router,
    {
        "order_status": "order_status",
        "product_query": "product_query",
        "returns": "returns",
        "recommendation": "recommendation",
        "fallback": "fallback",
    },
)

# Agent -> Composer
builder.add_edge(
    "order_status",
    "response_composer"
)

builder.add_edge(
    "product_query",
    "response_composer"
)

builder.add_edge(
    "returns",
    "response_composer"
)

builder.add_edge(
    "recommendation",
    "response_composer"
)

builder.add_edge(
    "fallback",
    "response_composer"
)

# Composer -> Memory
builder.add_edge(
    "response_composer",
    "memory_update"
)

# Memory -> END
builder.add_edge(
    "memory_update",
    END
)

graph = builder.compile()

def run_agent(state):
    return graph.invoke(state)