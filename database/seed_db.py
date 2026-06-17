from faker import Faker
from sqlalchemy import create_engine, text
import random
import os

DB_FILE = "ecommerce.db"

if os.path.exists(DB_FILE):
    os.remove(DB_FILE)

engine = create_engine(f"sqlite:///{DB_FILE}")

fake = Faker()
Faker.seed(42)
random.seed(42)

with engine.begin() as conn:

    conn.execute(text("""
    CREATE TABLE customers(
        customer_id TEXT PRIMARY KEY,
        name TEXT,
        email TEXT,
        phone TEXT,
        address TEXT
    )
    """))

    conn.execute(text("""
    CREATE TABLE products(
        product_id TEXT PRIMARY KEY,
        product_name TEXT,
        category TEXT,
        price REAL,
        rating REAL,
        stock INTEGER
    )
    """))

    conn.execute(text("""
    CREATE TABLE orders(
        order_id TEXT PRIMARY KEY,
        customer_id TEXT,
        product_id TEXT,
        quantity INTEGER,
        total_amount REAL,
        status TEXT,
        tracking_number TEXT,
        order_date TEXT,
        estimated_delivery TEXT,
        FOREIGN KEY(customer_id)
            REFERENCES customers(customer_id),
        FOREIGN KEY(product_id)
            REFERENCES products(product_id)
    )
    """))

    conn.execute(text("""
    CREATE TABLE returns(
        return_id TEXT PRIMARY KEY,
        order_id TEXT,
        status TEXT,
        refund_amount REAL,
        reason TEXT,
        FOREIGN KEY(order_id)
            REFERENCES orders(order_id)
    )
    """))

print("Tables Created")

# ----------------------------
# CUSTOMERS
# ----------------------------

customers = []

for i in range(1, 51):
    customers.append({
        "customer_id": f"C{i:03}",
        "name": fake.name(),
        "email": fake.email(),
        "phone": fake.phone_number(),
        "address": fake.address().replace("\n", ", ")
    })

with engine.begin() as conn:
    conn.execute(
        text("""
        INSERT INTO customers
        VALUES (
        :customer_id,
        :name,
        :email,
        :phone,
        :address
        )
        """),
        customers
    )

print("50 Customers Inserted")

# ----------------------------
# PRODUCTS
# ----------------------------

# ----------------------------
# PRODUCTS
# ----------------------------

categories = [
    "Electronics",
    "Clothing",
    "Home",
    "Books",
    "Sports"
]

products = []

for i in range(1, 41):

    category = random.choice(categories)

    stock = random.randint(1, 150)

    if i <= 5:
        stock = 0

    products.append({
        "product_id": f"P{i:03}",
        "product_name": f"{category} Product {i}",
        "category": category,
        "price": round(
            random.uniform(10, 500),
            2
        ),
        "rating": round(
            random.uniform(3.0, 5.0),
            1
        ),
        "stock": stock
    })

with engine.begin() as conn:

    conn.execute(
        text("""
        INSERT INTO products
        VALUES(
            :product_id,
            :product_name,
            :category,
            :price,
            :rating,
            :stock
        )
        """),
        products
    )

print("40 Products Inserted")

# ----------------------------
# ORDERS
# ----------------------------

statuses = [
    "processing",
    "shipped",
    "delivered",
    "cancelled"
]

orders = []

order_counter = 1

# ensure 10 customers have multiple orders

for cust in customers[:10]:

    for _ in range(3):

        product = random.choice(products)

        qty = random.randint(1, 4)

        status = random.choice(statuses)

        orders.append({
            "order_id": f"O{order_counter:04}",
            "customer_id": cust["customer_id"],
            "product_id": product["product_id"],
            "quantity": qty,
            "total_amount": round(product["price"] * qty, 2),
            "status": status,
            "tracking_number":
                fake.uuid4()[:12]
                if status == "shipped"
                else None,
            "order_date": str(fake.date_this_year()),
            "estimated_delivery":
                str(fake.date_this_year())
        })

        order_counter += 1

for _ in range(90):

    customer = random.choice(customers)
    product = random.choice(products)

    qty = random.randint(1, 4)

    status = random.choice(statuses)

    orders.append({
        "order_id": f"O{order_counter:04}",
        "customer_id": customer["customer_id"],
        "product_id": product["product_id"],
        "quantity": qty,
        "total_amount": round(product["price"] * qty, 2),
        "status": status,
        "tracking_number":
            fake.uuid4()[:12]
            if status == "shipped"
            else None,
        "order_date": str(fake.date_this_year()),
        "estimated_delivery":
            str(fake.date_this_year())
    })

    order_counter += 1

with engine.begin() as conn:
    conn.execute(
        text("""
        INSERT INTO orders
        VALUES (
        :order_id,
        :customer_id,
        :product_id,
        :quantity,
        :total_amount,
        :status,
        :tracking_number,
        :order_date,
        :estimated_delivery
        )
        """),
        orders
    )

print(f"{len(orders)} Orders Inserted")

# ----------------------------
# RETURNS
# only delivered orders
# ----------------------------

delivered_orders = [
    o for o in orders
    if o["status"] == "delivered"
]

returns = []

for i, order in enumerate(
    delivered_orders[:20],
    start=1
):

    returns.append({
        "return_id": f"R{i:03}",
        "order_id": order["order_id"],
        "status": random.choice(
            ["pending", "approved"]
        ),
        "refund_amount":
            order["total_amount"],
        "reason":
            random.choice([
                "Damaged",
                "Wrong Item",
                "Not Needed"
            ])
    })

with engine.begin() as conn:
    conn.execute(
        text("""
        INSERT INTO returns
        VALUES (
        :return_id,
        :order_id,
        :status,
        :refund_amount,
        :reason
        )
        """),
        returns
    )

print("20 Returns Inserted")

print("\nDATABASE CREATED SUCCESSFULLY")