import os
import random
import psycopg2
from faker import Faker
from dotenv import load_dotenv

load_dotenv()  # читає .env у корені проєкту

DB_NAME = os.getenv("PGDATABASE", "task_management")
DB_USER = os.getenv("PGUSER", "postgres")
DB_PASSWORD = os.getenv("PGPASSWORD", "")
DB_HOST = os.getenv("PGHOST", "localhost")
DB_PORT = os.getenv("PGPORT", "5432")

fake = Faker()

def main():
    conn = None
    cur = None
    try:
        conn = psycopg2.connect(
            dbname=DB_NAME, user=DB_USER, password=DB_PASSWORD,
            host=DB_HOST, port=DB_PORT
        )
        cur = conn.cursor()

        # 1) Статуси
        statuses = ['new', 'in progress', 'completed']
        for s in statuses:
            cur.execute(
                "INSERT INTO status (name) VALUES (%s) ON CONFLICT (name) DO NOTHING;",
                (s,)
            )

        # 2) Користувачі
        for _ in range(10):
            fullname = fake.name()
            email = fake.unique.email()
            cur.execute(
                "INSERT INTO users (fullname, email) VALUES (%s, %s) ON CONFLICT (email) DO NOTHING;",
                (fullname, email)
            )

        # id-шники
        cur.execute("SELECT id FROM users;")
        user_ids = [u[0] for u in cur.fetchall()]

        cur.execute("SELECT id FROM status;")
        status_ids = [s[0] for s in cur.fetchall()]

        # 3) Завдання
        for _ in range(20):
            title = fake.sentence(nb_words=4)
            description = fake.text(max_nb_chars=150)
            status_id = random.choice(status_ids)
            user_id = random.choice(user_ids)
            cur.execute(
                """
                INSERT INTO tasks (title, description, status_id, user_id)
                VALUES (%s, %s, %s, %s);
                """,
                (title, description, status_id, user_id)
            )

        conn.commit()
        print("✅ Дані успішно додано!")
    except Exception as e:
        if conn:
            conn.rollback()
        print(f"❌ Помилка seed: {e}")
    finally:
        if cur:
            try: cur.close()
            except Exception: pass
        if conn:
            conn.close()

if __name__ == "__main__":
    main()
