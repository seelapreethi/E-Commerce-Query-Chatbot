import re

from database.db_tools import run_query
from observability.trace_helper import trace_and_return


def extract_order_id(message):

    match = re.search(
        r"O\d{4}",
        message,
        re.IGNORECASE
    )

    if match:
        return match.group().upper()

    return None


def order_status_agent(state):

    message = state["messages"][-1]

    order_id = extract_order_id(message)

    if not order_id:
        order_id = (
            state
            .get("follow_up_context", {})
            .get("order_id")
        )

    customer_id = state["customer_id"]

    if order_id:

        rows = run_query(
            """
            SELECT *
            FROM orders
            WHERE order_id=:id
            """,
            {"id": order_id}
        )

        if not rows:

            state["response"] = (
                "I could not find that order. "
                "Please confirm the order ID."
            )

            return trace_and_return(
                "order_status",
                state
            )

        order = rows[0]

        state["db_query_results"] = {
            "order_id": order_id
        }

        status = order["status"]

        if status == "shipped":

            state["response"] = (
                f"Order {order_id} has shipped.\n"
                f"Tracking Number: "
                f"{order['tracking_number']}\n"
                f"Estimated Delivery: "
                f"{order['estimated_delivery']}"
            )

        elif status == "processing":

            state["response"] = (
                f"Order {order_id} "
                f"is currently processing.\n"
                f"Estimated delivery: "
                f"{order['estimated_delivery']}"
            )

        elif status == "cancelled":

            state["response"] = (
                f"Order {order_id} "
                f"was cancelled.\n"
                f"Refund processing "
                f"has been initiated."
            )

        else:

            state["response"] = (
                f"Order {order_id} "
                f"was delivered on "
                f"{order['estimated_delivery']}."
            )

        return trace_and_return(
            "order_status",
            state
        )

    orders = run_query(
        """
        SELECT *
        FROM orders
        WHERE customer_id=:cid
        AND status IN
        ('processing','shipped')
        """,
        {"cid": customer_id}
    )

    if len(orders) == 0:

        state["response"] = (
            "I couldn't find any active orders."
        )

    elif len(orders) == 1:

        order = orders[0]

        state["db_query_results"] = {
            "order_id":
                order["order_id"]
        }

        state["response"] = (
            f"Your order "
            f"{order['order_id']} "
            f"is {order['status']}."
        )

    else:

        ids = [
            o["order_id"]
            for o in orders
        ]

        state["response"] = (
            "You have multiple active orders:\n"
            + "\n".join(ids)
            + "\nWhich one are you asking about?"
        )

    return trace_and_return(
        "order_status",
        state
    )