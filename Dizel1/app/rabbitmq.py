import pika
import os

RABBITMQ_URL = os.getenv("RABBITMQ_URL")

class RabbitMQClient:
    def __init__(self, queue_name):
        self.queue_name = queue_name
        self.connection = pika.BlockingConnection(pika.URLParameters(RABBITMQ_URL))
        self.channel = self.connection.channel()

        # Указываем, что очередь не должна быть исключительной
        self.channel.queue_declare(queue=queue_name, exclusive=False)

    def publish(self, message):
        self.channel.basic_publish(exchange='', routing_key=self.queue_name, body=message)

    def close(self):
        self.connection.close()





# import pika
# import os

# RABBITMQ_URL = os.getenv("RABBITMQ_URL")

# if not RABBITMQ_URL:
#     raise ValueError("RABBITMQ_URL environment variable not set")

# print(f"Connecting to RabbitMQ at {RABBITMQ_URL}")

# class RabbitMQClient:
#     def __init__(self, queue_name):
#         self.queue_name = queue_name
#         try:
#             self.connection = pika.BlockingConnection(pika.URLParameters(RABBITMQ_URL))
#             self.channel = self.connection.channel()
#             self.channel.queue_declare(queue=queue_name)
#         except pika.exceptions.AMQPConnectionError as e:
#             print(f"Failed to connect to RabbitMQ: {e}")
#             raise

#     def publish(self, message):
#         self.channel.basic_publish(exchange='', routing_key=self.queue_name, body=message)

#     def close(self):
#         self.connection.close()

# rabbitmq_client = RabbitMQClient(queue_name='my_queue')
