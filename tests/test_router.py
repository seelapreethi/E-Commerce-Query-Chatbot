from graph.graph_builder import graph


state = {

    "customer_id": "C001",

    "messages": [
        "Suggest some electronics"
    ],

    "intent": "",

    "active_sub_agent": "",

    "db_query_results": {},

    "follow_up_context": {},

    "escalation_flag": False,

    "turn_count": 1,

    "unresolved_count": 0,

    "last_intent": "",

    "response": ""
}

result = graph.invoke(state)

print()

print("Intent:")
print(result["intent"])

print()

print("Response:")
print(result["response"])