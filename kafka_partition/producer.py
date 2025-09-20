from kafka import KafkaProducer
import json
import time
import random

# --- Configuration ---
KAFKA_BROKER_URL = "localhost:9092"
KAFKA_TOPIC_NAME = "order_topic"

# --- Sample Data ---
sample_orders = [
    {'category': 'electronics', 'sale_value': 1200},
    {'category': 'clothing',    'sale_value': 50},
    {'category': 'books',       'sale_value': 20},
    {'category': 'electronics', 'sale_value': 150},
    {'category': 'books',       'sale_value': 15},
    {'category': 'clothing',    'sale_value': 75},
    {'category': 'electronics', 'sale_value': 900},
    {'category': 'books',       'sale_value': 35},
    {'category': 'clothing',    'sale_value': 110},
    {'category': 'electronics', 'sale_value': 5000},
]

if __name__ == "__main__":
    print("🚀 Starting keyed producer...")
    producer = KafkaProducer(
        bootstrap_servers=KAFKA_BROKER_URL,
        # Encode keys and values as bytes
        key_serializer=lambda k: k.encode('utf-8'),
        value_serializer=lambda v: json.dumps(v).encode('utf-8')
    )

    for order in sample_orders:
        category = order['category']
        
        # The 'key' parameter is what Kafka uses for partitioning.
        # All messages with the same key go to the same partition.
        producer.send(KAFKA_TOPIC_NAME, key=category, value=order)
        print(f"Sent order for category: '{category}', value: {order['sale_value']}")
        time.sleep(0.5)

    # Block until all messages are sent
    producer.flush()
    print("\n✅ All keyed orders have been sent.")

