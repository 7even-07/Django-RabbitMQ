import pika
import json
import time

RABBITMQ_HOST = "rabbitmq"

def connect():
    while True:
        try:
            connection = pika.BlockingConnection(
                pika.ConnectionParameters(host=RABBITMQ_HOST)
            )
            return connection
        except pika.exceptions.AMQPConnectionError:
            print("⏳ Waiting for RabbitMQ...")
            time.sleep(5)

connection = connect()
channel = connection.channel()
channel.queue_declare(queue="items")

def callback(ch, method, properties, body):
    data = json.loads(body)
    print(f"📦 Item received: {data}")

channel.basic_consume(
    queue="items",
    on_message_callback=callback,
    auto_ack=True
)

print("🐇 Worker started. Waiting for messages...")
channel.start_consuming()
