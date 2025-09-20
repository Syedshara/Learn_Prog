import psycopg2
import time


from config import DATABASE_URL

def send_promotional_emails():
    
    print("🚀 Starting the promotional email batch job...")

    conn = psycopg2.connect(DATABASE_URL)
    print("✅ Application connected to Neon database.")
    

    batch_size = 1000
    emails_sent = 0

    try:
    
        with conn.cursor(name='email_sender_cursor') as cur:


            cur.execute("SELECT email, full_name FROM customers;")

            # 2. Start a loop to FETCH data from the cursor in batches.
            while True:
                # 3. FETCH a batch of rows from the cursor's current position.
                records = cur.fetchmany(batch_size)
                
                # If fetchmany returns an empty list, we've reached the end of the data.
                if not records:
                    break
                
                print(f"\n--- Processing a batch of {len(records)} customers ---")
                
                # 4. Process the small batch that is now in our application's memory.
                for record in records:
                    email, name = record
                    
                    # Simulate sending an email
                    # print(f"  Sending email to: {name} <{email}>")
                    emails_sent += 1

                print(f"Batch processed. Total emails sent so far: {emails_sent}")
                time.sleep(1) # Pause to simulate the time it takes to send emails

    except Exception as e:
        print(f"\n❌ An error occurred: {e}")
    finally:
        # 5. CLOSE the connection. The cursor is automatically closed with the transaction.
        conn.close()
        print("\n✅ Email batch job complete. Connection closed.")


if __name__ == "__main__":
    send_promotional_emails()

