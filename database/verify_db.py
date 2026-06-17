from sqlalchemy import create_engine, text

engine = create_engine(
    "sqlite:///ecommerce.db"
)

tables = [
    "customers",
    "products",
    "orders",
    "returns"
]

with engine.connect() as conn:

    print("\nROW COUNTS")

    for table in tables:

        count = conn.execute(
            text(
                f"SELECT COUNT(*) FROM {table}"
            )
        ).scalar()

        print(
            f"{table}: {count}"
        )

    print("\nRETURNS VALIDATION")

    invalid = conn.execute(text("""
        SELECT COUNT(*)
        FROM returns r
        LEFT JOIN orders o
        ON r.order_id = o.order_id
        WHERE o.order_id IS NULL
    """)).scalar()

    if invalid == 0:
        print("PASS")
    else:
        print("FAIL")

print("\nVerification Complete")