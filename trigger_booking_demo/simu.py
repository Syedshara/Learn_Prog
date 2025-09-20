import psycopg2
import time
from config import DATABASE_URL

def run_application_simulation():
    """
    Simulates an application performing transactions that will
    automatically fire the trigger in the database.
    """
    print("🚀 Starting application simulation...")
    if "user:password" in DATABASE_URL:
        print("\n🛑 STOP: Please paste your actual Neon database URL into config.py before running.")
        return

    conn = psycopg2.connect(DATABASE_URL)
    cur = conn.cursor()
    print("✅ Application connected to Neon database.")

    # --- Transaction 1: A successful deposit ---
    print("\n--- Processing Transaction 1: Deposit of ₹2500 for Mog ---")
    cur.execute(
        "UPDATE wallets SET balance = balance + 2500.00 WHERE user_id = 'Mog';"
    )
    conn.commit()
    print("Deposit successful. The trigger should have fired.")
    time.sleep(1)

    # --- Transaction 2: A withdrawal ---
    print("\n--- Processing Transaction 2: Withdrawal of ₹500 for Mog ---")
    cur.execute(
        "UPDATE wallets SET balance = balance - 500.00 WHERE user_id = 'Mog';"
    )
    conn.commit()
    print("Withdrawal successful. The trigger should have fired.")
    time.sleep(1)
    
    # --- Transaction 3: An update that doesn't change the balance ---
    print("\n--- Processing Transaction 3: An update with no change ---")
    cur.execute(
        "UPDATE wallets SET full_name = 'Mog Chennaivasan' WHERE user_id = 'Mog';"
    )
    conn.commit()
    print("User's name updated. The trigger should NOT have created a log for this.")
    time.sleep(1)

    # --- Final Step: Display the results ---
    print("\n--- Simulation complete. Fetching final state from database: ---")

    # Display the final state of the wallets table
    print("\nFinal Wallet State:")
    cur.execute("SELECT user_id, full_name, balance FROM wallets;")
    wallet_state = cur.fetchone()
    print(f"  User: {wallet_state[0]}, Name: {wallet_state[1]}, Balance: ₹{wallet_state[2]}")

    # Display the complete audit log
    print("\nComplete Payment Audit Log:")
    cur.execute("SELECT log_id, user_id, change_time, old_balance, new_balance FROM payment_audit_log ORDER BY log_id;")
    audit_logs = cur.fetchall()
    if not audit_logs:
        print("  Log is empty.")
    else:
        for log in audit_logs:
            # Formatting the timestamp to be more readable for Chennai time
            local_time = log[2].strftime('%Y-%m-%d %I:%M:%S %p %Z')
            print(
                f"  Log ID: {log[0]} | User: {log[1]} | Time: {local_time} | "
                f"Old Balance: ₹{log[3]} -> New Balance: ₹{log[4]}"
            )

    cur.close()
    conn.close()

if __name__ == "__main__":
    run_application_simulation()
