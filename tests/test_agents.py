from graph.graph_builder import graph


def run(message, state):

    result = graph.invoke(state)

    print("\n")
    print("USER:", message)
    print("BOT :", result["response"])
    print(
        "CONTEXT:",
        result["follow_up_context"]
    )

    return result


state = {

    "customer_id": "C009",

    "messages": [],

    "intent": "",

    "active_sub_agent": "",

    "db_query_results": {},

    "follow_up_context": {},

    "escalation_flag": False,

    "turn_count": 0,

    "unresolved_count": 0,

    "last_intent": "",

    "response": ""
}


# -------------------------
# Order Status
# -------------------------

state["messages"] = [
    "track my order"
]

state = run(
    "track my order",
    state
)

# -------------------------
# Follow-up Return Question
# -------------------------

state["messages"] = [
    "Can I return it?"
]

state = run(
    "Can I return it?",
    state
)

# -------------------------
# Recommendations
# -------------------------

state["messages"] = [
    "recommend electronics"
]

state = run(
    "recommend electronics",
    state
)

# -------------------------
# Existing Product
# -------------------------

state["messages"] = [
    "price of Sports Product 10"
]

state = run(
    "price of Sports Product 10",
    state
)