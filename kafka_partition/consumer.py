from kafka import KafkaConsumer
import json
import os

# --- Configuration ---
KAFKA_BROKER_URL = "localhost:9092"
KAFKA_TOPIC_NAME = "order_topic"
KAFKA_CONSUMER_GROUP = "sales_sum_group" # All workers must share the same group ID

if __name__ == "__main__":
    worker_id = f"Worker-{os.getpid()}"
    print(f"🚦 {worker_id} is starting...")

    consumer = KafkaConsumer(
        KAFKA_TOPIC_NAME,
        bootstrap_servers=KAFKA_BROKER_URL,
        group_id=KAFKA_CONSUMER_GROUP,
        auto_offset_reset='earliest',
        # Decode keys and values from bytes
        key_deserializer=lambda k: k.decode('utf-8'),
        value_deserializer=lambda v: json.loads(v.decode('utf-8'))
    )
    
    # This dictionary will store the sums for this specific worker
    category_sums = {}
    print(f"✅ {worker_id} is waiting for messages...")

    for message in consumer:
        category = message.key
        order = message.value
        sale_value = order['sale_value']

        # Update the sum for the category. `setdefault` initializes it to 0 if new.
        category_sums.setdefault(category, 0)
        category_sums[category] += sale_value
        
        # This print statement is key: it shows which worker is handling which partition/category
        print(
            f"[{worker_id} | Partition: {message.partition}] "
            f"Processed a sale for '{category}'. "
            f"Current sums for this worker: {category_sums}"
        )



### How to Run and See Parallelism in Action

# 1.  **Start your local Kafka cluster** with `docker-compose up -d`.
# 2.  **Open at least two (or three) separate terminals.**
# 3.  **In each terminal, start a consumer:**
#     ```bash
#     # In Terminal 1
#     python consumer.py

#     # In Terminal 2
#     python consumer.py
#     ```
#     You will see them start up and wait.
# 4.  **Open a final terminal and run the producer:**
#     ```bash
#     python producer.py
#     ```

# **Expected Output:**
# You will immediately see the consumers in the other terminals spring to life. The magic is in what they print. You will notice that **one worker will only ever process `electronics` messages**, while **the other worker will only ever process `clothing` and `books` messages** (or some combination depending on how many partitions and consumers you have).

# For example:
# ```
# # Terminal 1 Output
# [Worker-12345 | Partition: 0] Processed a sale for 'electronics'. Current sums for this worker: {'electronics': 1200}
# [Worker-12345 | Partition: 0] Processed a sale for 'electronics'. Current sums for this worker: {'electronics': 1350}
# ...

# # Terminal 2 Output
# [Worker-56789 | Partition: 1] Processed a sale for 'clothing'. Current sums for this worker: {'clothing': 50}
# [Worker-56789 | Partition: 2] Processed a sale for 'books'. Current sums for this worker: {'clothing': 50, 'books': 20}
# ...

