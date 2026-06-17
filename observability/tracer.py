import json
import uuid
from datetime import datetime
from pathlib import Path

TRACE_DIR = Path(
    "observability/traces"
)

TRACE_DIR.mkdir(
    parents=True,
    exist_ok=True
)


def create_trace(
    node_name,
    state
):

    trace = {

        "trace_id":
            str(uuid.uuid4()),

        "timestamp":
            datetime.utcnow().isoformat(),

        "node":
            node_name,

        "intent":
            state.get("intent"),

        "customer_id":
            state.get("customer_id"),

        "environment":
            "development",

        "escalated":
            state.get(
                "escalation_flag",
                False
            ),

        "follow_up_context":
            state.get(
                "follow_up_context",
                {}
            ),

        "response":
            state.get(
                "response",
                ""
            )
    }

    filename = (
        TRACE_DIR /
        f"{trace['trace_id']}.json"
    )

    with open(
        filename,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            trace,
            f,
            indent=4
        )