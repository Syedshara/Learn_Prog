# run_concurrent_test.py
import threading
import requests
import time

API_URL = "http://127.0.0.1:5000/book"
SEAT_TO_BOOK = "A14"
USERS = ["Alice", "Bob", "Charlie", "David", "Eve"]

def attempt_booking(user_id):
    """Function to be run by each thread, simulating a user."""
    print(f"[{user_id}] is attempting to book seat {SEAT_TO_BOOK}...")
    try:
        response = requests.post(API_URL, json={"user_id": user_id, "seat_id": SEAT_TO_BOOK})
        print(f"[{user_id}] Response: {response.status_code} -> {response.json()}")
    except requests.exceptions.RequestException as e:
        print(f"[{user_id}] Error: Could not connect to server. Is app.py running? {e}")

if __name__ == "__main__":
    threads = []
    print(f"--- Simulating {len(USERS)} users trying to book seat '{SEAT_TO_BOOK}' ---")
    
    for user in USERS:
        thread = threading.Thread(target=attempt_booking, args=(user,))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    print("\n--- ✅ All booking attempts complete. ---")
    print("Only one user should have succeeded (Status 200).")