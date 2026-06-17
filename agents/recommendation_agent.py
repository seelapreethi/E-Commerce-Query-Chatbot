import re

from database.db_tools import run_query
from observability.trace_helper import trace_and_return


def recommendation_agent(state):

    message = (
        state["messages"][-1]
        .lower()
    )

    customer_id = state["customer_id"]

    # -----------------------------------
    # Budget Detection
    # -----------------------------------

    budget = None

    budget_match = re.search(
        r"(\d+)",
        message
    )

    if budget_match:

        budget = float(
            budget_match.group(1)
        )

    # -----------------------------------
    # Category Detection
    # -----------------------------------

    categories = [
        "Electronics",
        "Clothing",
        "Home",
        "Books",
        "Sports"
    ]

    requested_category = None

    for category in categories:

        if category.lower() in message:

            requested_category = (
                category
            )

            break

    # -----------------------------------
    # Purchase History
    # -----------------------------------

    purchased = run_query(
        """
        SELECT DISTINCT p.category
        FROM orders o
        JOIN products p
        ON o.product_id = p.product_id
        WHERE o.customer_id = :cid
        """,
        {
            "cid":
            customer_id
        }
    )

    purchased_categories = {
        row["category"]
        for row in purchased
    }

    # -----------------------------------
    # Category Specific Request
    # -----------------------------------

    if requested_category:

        rows = run_query(
            """
            SELECT *
            FROM products
            WHERE category=:cat
            """,
            {
                "cat":
                requested_category
            }
        )

    else:

        rows = run_query(
            """
            SELECT *
            FROM products
            """
        )

        # Assignment requirement:
        # Recommend categories
        # user hasn't bought from

        if purchased_categories:

            rows = [

                p

                for p in rows

                if p["category"]
                not in purchased_categories

            ]

    # -----------------------------------
    # Budget Filter
    # -----------------------------------

    if budget:

        rows = [

            p

            for p in rows

            if p["price"] <= budget

        ]

    # -----------------------------------
    # Stock Filter
    # -----------------------------------

    rows = [

        p

        for p in rows

        if p["stock"] > 0

    ]

    # -----------------------------------
    # Sort by Rating
    # -----------------------------------

    rows = sorted(
        rows,
        key=lambda x: x["rating"],
        reverse=True
    )

    top_products = rows[:5]

    if not top_products:

        state["response"] = (
            "No recommendations found."
        )

        return trace_and_return(
            "recommendation",
            state
        )

    recommendations = []

    for product in top_products:

        recommendations.append(

            f"{product['product_name']} "
            f"(${product['price']}) "
            f"⭐{product['rating']}"

        )

    state["response"] = (

        "Recommended Products:\n"

        + "\n".join(recommendations)

    )

    return trace_and_return(
        "recommendation",
        state
    )