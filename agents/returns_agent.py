from database.db_tools import run_query
from observability.trace_helper import trace_and_return


def returns_agent(state):

    order_id = (
        state
        .get("follow_up_context", {})
        .get("order_id")
    )

    if not order_id:

        state["response"] = (
            "Please provide your order ID."
        )

        return trace_and_return(
            "returns",
            state
        )

    existing = run_query(
        """
        SELECT *
        FROM returns
        WHERE order_id=:oid
        """,
        {"oid": order_id}
    )

    if existing:

        ret = existing[0]

        state["db_query_results"] = {
            "return_id":
                ret["return_id"]
        }

        if ret["status"] == "approved":

            state["response"] = (
                f"Return approved.\n"
                f"Refund Amount: "
                f"${ret['refund_amount']}\n"
                f"Expected refund "
                f"in 5-7 business days."
            )

        else:

            state["response"] = (
                f"Return status: "
                f"{ret['status']}."
            )

        return trace_and_return(
            "returns",
            state
        )

    order = run_query(
        """
        SELECT *
        FROM orders
        WHERE order_id=:oid
        """,
        {"oid": order_id}
    )

    if not order:

        state["response"] = (
            "Order not found."
        )

        return trace_and_return(
            "returns",
            state
        )

    order = order[0]

    if order["status"] == "delivered":

        state["response"] = (
            f"Order {order_id} "
            f"is eligible for return.\n"
            f"Return request initiated."
        )

    else:

        state["response"] = (
            "This order is not eligible "
            "for return because it has "
            "not been delivered."
        )

    return trace_and_return(
        "returns",
        state
    )