from pathlib import Path
import sqlite3
import json

print("\nPROJECT VERIFICATION\n")

# ------------------
# DATABASE
# ------------------

db_exists = Path(
    "ecommerce.db"
).exists()

print(
    "Database:",
    "PASS" if db_exists else "FAIL"
)

# ------------------
# TABLES
# ------------------

if db_exists:

    conn = sqlite3.connect(
        "ecommerce.db"
    )

    cur = conn.cursor()

    tables = [
        "customers",
        "products",
        "orders",
        "returns"
    ]

    for table in tables:

        cur.execute(
            f"""
            SELECT COUNT(*)
            FROM {table}
            """
        )

        count = cur.fetchone()[0]

        print(
            f"{table}: {count}"
        )

    conn.close()

# ------------------
# PROMPTS
# ------------------

prompt_dir = Path("prompts")

required_prompts = [

    "order_status.txt",

    "product_query.txt",

    "returns.txt",

    "recommendation.txt",

    "fallback.txt"
]

for prompt in required_prompts:

    exists = (
        prompt_dir / prompt
    ).exists()

    print(
        prompt,
        "PASS"
        if exists
        else "FAIL"
    )

# ------------------
# TRACE CHECK
# ------------------

trace_dir = Path(
    "observability/traces"
)

trace_count = len(
    list(
        trace_dir.glob("*.json")
    )
)

print(
    f"Trace Files: "
    f"{trace_count}"
)

# ------------------
# EVAL DATASET
# ------------------

dataset = Path(
    "evals/intent_dataset.json"
)

print(
    "Dataset:",
    "PASS"
    if dataset.exists()
    else "FAIL"
)

print("\nVerification Done")