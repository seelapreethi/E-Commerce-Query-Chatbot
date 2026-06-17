from sqlalchemy import create_engine, text

engine = create_engine(
    "sqlite:///ecommerce.db"
)

def run_query(query, params=None):

    with engine.connect() as conn:

        result = conn.execute(
            text(query),
            params or {}
        )

        rows = result.mappings().all()

        return [
            dict(row)
            for row in rows
        ]