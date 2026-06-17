from database.db_tools import run_query

print(
    "\nPRODUCT COUNT:",
    len(
        run_query(
            "SELECT * FROM products"
        )
    )
)

print(
    "\nORDER COUNT:",
    len(
        run_query(
            "SELECT * FROM orders"
        )
    )
)

print(
    "\nRETURN COUNT:",
    len(
        run_query(
            "SELECT * FROM returns"
        )
    )
)

print(
    "\nCUSTOMER COUNT:",
    len(
        run_query(
            "SELECT * FROM customers"
        )
    )
)

print(
    "\nSAMPLE PRODUCTS:"
)

rows = run_query(
    """
    SELECT product_name
    FROM products
    LIMIT 10
    """
)

for row in rows:

    print(
        row["product_name"]
    )