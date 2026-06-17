from graph.graph_builder import run_agent

print("\nE-Commerce Support Chatbot")
print("Type 'exit' to quit.\n")

state = {

    "customer_id": "C001",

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

while True:

    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        break

    state["messages"].append(user_input)

    state["turn_count"] += 1

    result = run_agent(state)

    print(
        "\nBot:",
        result["response"]
    )

    state = result

print("\nSession Ended")