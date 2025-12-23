import pika
import json

def publish_item(item):
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host="rabbitmq")
    )
    channel = connection.channel()
    channel.queue_declare(queue="items")

    channel.basic_publish(
        exchange="",
        routing_key="items",
        body=json.dumps({
            "id": item.id,
            "name": item.name
        })
    )

    connection.close()