import psycopg2
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker('en_IN')

conn = psycopg2.connect(
    dbname="fintrack",
    user="fintrack_user",
    password="fintrack123",
    host="localhost",
    port="5432"
)
cur = conn.cursor()

# Seed merchants
merchants = [
    ("Swiggy", "Food & Dining", "Bengaluru"),
    ("Zomato", "Food & Dining", "Bengaluru"),
    ("Amazon", "E-Commerce", "Mumbai"),
    ("Flipkart", "E-Commerce", "Bengaluru"),
    ("Ola", "Transport", "Bengaluru"),
    ("Uber", "Transport", "Mumbai"),
    ("BESCOM", "Utilities", "Bengaluru"),
    ("Airtel", "Telecom", "Delhi"),
    ("Netflix", "Entertainment", "Mumbai"),
    ("BookMyShow", "Entertainment", "Bengaluru"),
    ("PharmEasy", "Healthcare", "Mumbai"),
    ("Myntra", "E-Commerce", "Bengaluru"),
]

for m in merchants:
    cur.execute(
        "INSERT INTO merchants (merchant_name, category, city) VALUES (%s, %s, %s) ON CONFLICT DO NOTHING",
        m
    )

# Seed users
user_ids = []
for _ in range(50):
    name = fake.name()
    email = fake.unique.email()
    phone = fake.phone_number()[:15]
    cur.execute(
        "INSERT INTO users (name, email, phone) VALUES (%s, %s, %s) RETURNING user_id",
        (name, email, phone)
    )
    user_ids.append(cur.fetchone()[0])

# Seed transactions (500 rows)
statuses = ['completed', 'completed', 'completed', 'failed', 'pending']
cur.execute("SELECT merchant_id FROM merchants")
merchant_ids = [r[0] for r in cur.fetchall()]

for _ in range(500):
    user_id    = random.choice(user_ids)
    merchant_id = random.choice(merchant_ids)
    amount     = round(random.uniform(50, 15000), 2)
    status     = random.choice(statuses)
    days_ago   = random.randint(0, 180)
    txn_date   = datetime.now() - timedelta(days=days_ago)
    cur.execute(
        """INSERT INTO transactions (user_id, merchant_id, amount, status, txn_date)
           VALUES (%s, %s, %s, %s, %s)""",
        (user_id, merchant_id, amount, status, txn_date)
    )

conn.commit()
cur.close()
conn.close()
print("✅ Seeded: 12 merchants, 50 users, 500 transactions")
