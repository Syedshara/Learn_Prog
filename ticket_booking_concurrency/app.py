# app.py
import time
import psycopg2
import redis
from flask import Flask, request, jsonify

# --- ⬇️ IMPORTANT: PASTE YOUR CONNECTION STRINGS HERE ⬇️ ---
DATABASE_URL = "postgresql://neondb_owner:npg_ciEn9t8IaZgz@ep-divine-base-agm2agt2-pooler.c-2.eu-central-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"

REDIS_URL = "redis://:Xvwq22B9QHuPLMoJ2LshM5fOVitI6YQg@redis-18237.c301.ap-south-1-1.ec2.redns.redis-cloud.com:18237"


# --- Configuration ---
app = Flask(__name__)
SEAT_LOCK_TIMEOUT = 600  # 10 minutes

# --- Connections ---
try:
    redis_client = redis.from_url(REDIS_URL)
    # Check if the connection is alive
    redis_client.ping()
    print("✅ Successfully connected to Redis Cloud.")
except redis.exceptions.ConnectionError as e:
    print(f"❌ Could not connect to Redis: {e}")
    redis_client = None

def get_db_connection():
    """Creates a new database connection."""
    return psycopg2.connect(DATABASE_URL)

@app.route('/book', methods=['POST'])
def book_seat():
    if "user:password" in DATABASE_URL or "password@" in REDIS_URL:
        return jsonify({"status": "error", "message": "Server is not configured. Please paste credentials in app.py."}), 500
    if not redis_client:
        return jsonify({"status": "error", "message": "Redis connection not available."}), 500

    data = request.get_json()
    user_id = data.get('user_id')
    seat_id = data.get('seat_id')
    show_id = 'show123'

    redis_key = f"lock:show:{show_id}:seat:{seat_id}"

    # 1. Attempt to acquire temporary lock in Redis
    is_lock_acquired = redis_client.set(redis_key, user_id, nx=True, ex=SEAT_LOCK_TIMEOUT)

    if not is_lock_acquired:
        return jsonify({"status": "error", "message": f"Seat {seat_id} is held by another user."}), 409

    print(f"User '{user_id}' acquired Redis lock for seat '{seat_id}'")

    conn = None
    try:
        conn = get_db_connection()
        conn.autocommit = False
        cur = conn.cursor()

        # 2. PESSIMISTIC LOCK: Lock the row in the database
        cur.execute("SELECT status FROM seats WHERE seat_id = %s FOR UPDATE", (seat_id,))
        seat = cur.fetchone()

        if seat and seat[0] == 'booked':
            conn.rollback()
            return jsonify({"status": "error", "message": f"Seat {seat_id} was already booked."}), 409

        # 3. Simulate payment processing
        print(f"User '{user_id}' is 'processing payment' for seat '{seat_id}'...")
        time.sleep(3)

        # 4. Update the seat status
        cur.execute("UPDATE seats SET status = 'booked', booked_by = %s WHERE seat_id = %s", (user_id, seat_id))
        
        # 5. Commit the transaction
        conn.commit()
        print(f"✅ User '{user_id}' successfully booked seat '{seat_id}'! Transaction committed.")
        
        return jsonify({"status": "success", "message": f"Seat {seat_id} booked by {user_id}."}), 200

    except (Exception, psycopg2.DatabaseError) as error:
        print(f"❌ Error during transaction for user '{user_id}': {error}")
        if conn:
            conn.rollback()
        return jsonify({"status": "error", "message": "Booking failed due to a server error."}), 500
    finally:
        if conn:
            conn.close()
        redis_client.delete(redis_key)
        print(f"User '{user_id}' released Redis lock for seat '{seat_id}'")

if __name__ == '__main__':
    app.run(debug=True, port=5000)


    