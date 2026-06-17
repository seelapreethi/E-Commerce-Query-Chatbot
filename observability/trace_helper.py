from observability.tracer import create_trace

def trace_and_return(node_name, state):
    create_trace(node_name, state)
    return state