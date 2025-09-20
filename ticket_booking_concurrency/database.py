# database_setup.py
import psycopg2

# --- ⬇️ IMPORTANT: PASTE YOUR NEON DATABASE URL HERE ⬇️ ---
DATABASE_URL = "postgresql://neondb_owner:npg_ciEn9t8IaZgz@ep-divine-base-agm2agt2-pooler.c-2.eu-central-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"


def setup_database():
    """Connects to the database and sets up the initial schema."""
    conn = None
    if "user:password" in DATABASE_URL:
        print("🛑 STOP: Please paste your actual database URL into the DATABASE_URL variable.")
        return

    try:
        print("Connecting to the database...")
        conn = psycopg2.connect(DATABASE_URL)
        cur = conn.cursor()

        print("Setting up the 'seats' table...")
        cur.execute("DROP TABLE IF EXISTS seats;")
        cur.execute("""
            CREATE TABLE seats (
                seat_id VARCHAR(10) PRIMARY KEY,
                show_id VARCHAR(10) NOT NULL,
                status VARCHAR(20) NOT NULL,
                booked_by VARCHAR(50)
            );
        """)

        print("Inserting 10 sample seats for 'show123'...")
        for i in range(10, 21):
            cur.execute(
                "INSERT INTO seats (seat_id, show_id, status) VALUES (%s, 'show123', 'available')",
                (f"A{i}",)
            )

        conn.commit()
        cur.close()
        print("✅ Database setup complete and successful.")

    except (Exception, psycopg2.DatabaseError) as error:
        print(f"❌ Error during database setup: {error}")
    finally:
        if conn is not None:
            conn.close()
            print("Database connection closed.")


if __name__ == '__main__':
    setup_database()