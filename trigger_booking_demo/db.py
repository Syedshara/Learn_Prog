import psycopg2
from config import DATABASE_URL

def setup_database_and_trigger():
    """
    Connects to Neon, creates the necessary tables, the trigger function,
    and attaches the trigger. This is a one-time setup.
    """
    print("Connecting to Neon database to set up schema and trigger...")
    if "user:password" in DATABASE_URL:
        print("\n🛑 STOP: Please paste your actual Neon database URL into config.py before running.")
        return

    conn = psycopg2.connect(DATABASE_URL)
    cur = conn.cursor()
    print("Connection successful.")

    print("Dropping old tables (if they exist) for a clean start...")
    cur.execute("DROP TABLE IF EXISTS wallets;")
    cur.execute("DROP TABLE IF EXISTS payment_audit_log;")

    # --- Step 1: Create the tables ---
    print("Creating 'wallets' table...")
    cur.execute("""
        CREATE TABLE wallets (
            user_id VARCHAR(255) PRIMARY KEY,
            full_name VARCHAR(255),
            balance NUMERIC(10, 2) NOT NULL CHECK (balance >= 0)
        );
    """)

    print("Creating 'payment_audit_log' table...")
    cur.execute("""
        CREATE TABLE payment_audit_log (
            log_id SERIAL PRIMARY KEY,
            user_id VARCHAR(255) NOT NULL,
            change_time TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
            old_balance NUMERIC(10, 2),
            new_balance NUMERIC(10, 2),
            notes TEXT
        );
    """)
    print("Tables created successfully.")

    # --- Step 2: Create the trigger function ---
    print("Creating the trigger function 'log_wallet_change'...")
    cur.execute("""
        CREATE OR REPLACE FUNCTION log_wallet_change()
        RETURNS TRIGGER AS $$
        BEGIN
            -- Only create a log if the balance actually changed.
            IF NEW.balance <> OLD.balance THEN
                INSERT INTO payment_audit_log(user_id, old_balance, new_balance, notes)
                VALUES(OLD.user_id, OLD.balance, NEW.balance, 'Wallet balance updated');
            END IF;
            RETURN NEW;
        END;
        $$ LANGUAGE plpgsql;
    """)
    print("Trigger function created successfully.")

    # --- Step 3: Create and attach the trigger ---
    print("Attaching the trigger 'wallet_update_audit_trigger' to the 'wallets' table...")
    cur.execute("""
        CREATE TRIGGER wallet_update_audit_trigger
        AFTER UPDATE ON wallets
        FOR EACH ROW
        EXECUTE FUNCTION log_wallet_change();
    """)
    print("Trigger attached successfully.")
    
    # --- Add sample data ---
    print("Inserting a sample user 'Mog' with a balance of 10000.00...")
    cur.execute(
        "INSERT INTO wallets (user_id, full_name, balance) VALUES (%s, %s, %s);",
        ('Mog', 'Mog User', 10000.00)
    )

    conn.commit()
    cur.close()
    conn.close()
    print("\n✅ Database setup on Neon is complete. The trigger is live.")

if __name__ == "__main__":
    setup_database_and_trigger()

