from typing import Any, Dict, List
from typing_extensions import TypedDict


class AgentState(TypedDict):

    customer_id: str

    messages: List[Any]

    intent: str

    active_sub_agent: str

    db_query_results: Dict

    follow_up_context: Dict

    escalation_flag: bool

    turn_count: int

    unresolved_count: int

    last_intent: str

    response: str