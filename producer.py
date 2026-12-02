import json
import uuid

# We did pip install confluent_kafka to get the confluent_kafka module
from confluent_kafka import Producer

producer_config = {
    "bootstrap.servers": "localhost:9092"
}

# Createes producer instance with the configuration we just created
producer = Producer(producer_config) 


def delivery_report(err, msg):
    if err:
        print(f"❌ Delivery failed: {err}")
    else:
        print(f"✅ Delivered {msg.value().decode("utf-8")}")
        print(f"✅ Delivered to {msg.topic()} : partition {msg.partition()} : at offset {msg.offset()}")

order = {
    "order_id": str(uuid.uuid4()),
    "user": "lara",
    "item": "frozen yogurt",
    "quantity": 10
}

# This turns the order into text (bytes) because Kafka doesn't accept python objects
value = json.dumps(order).encode("utf-8")

producer.produce(
    topic="orders",
    value=value,
    callback=delivery_report
)
# The flush() method ensures that all messages in the producer's buffer are sent to the 
# Kafka broker before the program exits. This is important because the produce() method is asynchronous, meaning it returns immediately and does not wait for the message to be sent. By calling flush(), we ensure that all messages are delivered before the program terminates.
producer.flush()