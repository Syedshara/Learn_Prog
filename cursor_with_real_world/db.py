import psycopg2
from config import DATABASE_URL

def setup_customer_table():
   
    print("Connecting to Neon database to set up the customer table...")
   

    conn = psycopg2.connect(DATABASE_URL)
    cur = conn.cursor()
    print("Connection successful.")


    print("Creating 'customers' table...")
    cur.execute("""
        CREATE TABLE customers (
            customer_id SERIAL PRIMARY KEY,
            email VARCHAR(255) NOT NULL,
            full_name VARCHAR(255),
            last_login TIMESTAMP WITH TIME ZONE
        );
    """)

    print("Inserting 10,000 sample customers... (This may take a moment)")
    from psycopg2.extras import execute_values
    customers_to_insert = [
        (f'customer{i}@example.com', f'Customer Name {i}') for i in range(1, 10001)
    ]
    execute_values(
        cur,
        "INSERT INTO customers (email, full_name) VALUES %s",
        customers_to_insert
    )
    
    conn.commit()
    cur.close()
    conn.close()
    print("\n✅ Customer table setup is complete with 10,000 records.")

if __name__ == "__main__":
    setup_customer_table()

