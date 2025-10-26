import psycopg2
from faker import Faker
import random

fake = Faker()

# Параметри підключення до бази даних
conn = psycopg2.connect(
    dbname="task_management",
    user="postgres",
    password="postgres",
    host="localhost",
    port="5432"
)

cur = conn.cursor()

# 1. Додаємо статуси
statuses = ['new', 'in progress', 'completed']
for s in statuses:
    cur.execute("INSERT INTO status (name) VALUES (%s) ON CONFLICT DO NOTHING;", (s,))

# 2. Додаємо користувачів
for _ in range(10):
    fullname = fake.name()
    email = fake.unique.email()
    cur.execute("INSERT INTO users (fullname, email) VALUES (%s, %s);", (fullname, email))

# 3. Додаємо завдання
cur.execute("SELECT id FROM users;")
user_ids = [u[0] for u in cur.fetchall()]

cur.execute("SELECT id FROM status;")
status_ids = [s[0] for s in cur.fetchall()]

for _ in range(20):
    title = fake.sentence(nb_words=4)
    description = fake.text(max_nb_chars=150)
    status_id = random.choice(status_ids)
    user_id = random.choice(user_ids)
    cur.execute(
        "INSERT INTO tasks (title, description, status_id, user_id) VALUES (%s, %s, %s, %s);",
        (title, description, status_id, user_id)
    )

conn.commit()
print("✅ Дані успішно додано!")

cur.close()
conn.close()
