import re
from difflib import get_close_matches

from database.db_tools import run_query
from observability.trace_helper import trace_and_return


def product_query_agent(state):

    message = (
        state["messages"][-1]
        .strip()
        .lower()
    )

    products = run_query(
        """
        SELECT *
        FROM products
        """
    )

    matches = []

    # -----------------------------------
    # Exact Product Name Search
    # -----------------------------------

    for product in products:

        product_name = (
            product["product_name"]
            .strip()
            .lower()
        )

        if product_name in message:

            matches.append(product)

    # -----------------------------------
    # Product Number Search
    # -----------------------------------

    if not matches:

        number_match = re.search(
            r"product\s+(\d+)",
            message,
            re.IGNORECASE
        )

        if number_match:

            target_number = int(
                number_match.group(1)
            )

            for product in products:

                product_name = (
                    product["product_name"]
                    .strip()
                    .lower()
                )

                product_match = re.search(
                    r"product\s+(\d+)",
                    product_name
                )

                if (
                    product_match
                    and int(
                        product_match.group(1)
                    ) == target_number
                ):
                    matches.append(product)

    # -----------------------------------
    # Multiple Matches
    # -----------------------------------

    if len(matches) > 1:

        state["response"] = (
            "I found multiple products:\n"
            + "\n".join(
                [
                    p["product_name"]
                    for p in matches
                ]
            )
            + "\nPlease specify which one."
        )

        return trace_and_return(
            "product_query",
            state
        )

    # -----------------------------------
    # Single Match
    # -----------------------------------

    if len(matches) == 1:

        product = matches[0]

        state["db_query_results"] = {
            "product_id":
            product["product_id"]
        }

        if product["stock"] > 0:

            state["response"] = (
                f"{product['product_name']}\n"
                f"Price: ${product['price']}\n"
                f"Rating: {product['rating']}\n"
                f"Stock: {product['stock']}"
            )

        else:

            alternatives = run_query(
                """
                SELECT *
                FROM products
                WHERE category=:cat
                AND stock > 0
                ORDER BY rating DESC
                LIMIT 3
                """,
                {
                    "cat":
                    product["category"]
                }
            )

            state["response"] = (
                f"{product['product_name']} "
                f"is out of stock.\n"
                f"Alternatives:\n"
                + "\n".join(
                    [
                        p["product_name"]
                        for p in alternatives
                    ]
                )
            )

        return trace_and_return(
            "product_query",
            state
        )

    # -----------------------------------
    # Fuzzy Search
    # -----------------------------------

    product_names = [
        p["product_name"]
        for p in products
    ]

    fuzzy = get_close_matches(
        message,
        product_names,
        n=5,
        cutoff=0.25
    )

    if fuzzy:

        state["response"] = (
            "Product not found.\n"
            "Did you mean:\n"
            + "\n".join(fuzzy)
        )

    else:

        state["response"] = (
            "Product not found."
        )

    return trace_and_return(
        "product_query",
        state
    )