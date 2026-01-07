import pika
from envar import RabbitMQVars as rv


class rabbitMQcon():

    def __init__(self,queue):
        self._connection = pika.BlockingConnection(
            pika.ConnectionParameters(host=rv.RABBITMQ_LOCAL_HOSTNAME,port=rv.RABBITMQ_PORT)
        )
        self._chanel = self._connection.channel()
        self.queue = queue
        self._chanel.queue_declare(queue=self.queue,durable=True)

    def callback(self,ch,method,properties,body: bytes):
        print(f"[{self.queue}] Consumed - {body.decode()}")

    def consume(self):
        self._chanel.basic_consume(queue=self.queue,on_message_callback=self.callback,auto_ack=True)
        self._chanel.start_consuming()

class rabbitMQprod():

    def __init__(self,queue = None,routing_key = None,exchange = ''):
        self._connection = pika.BlockingConnection(
            pika.ConnectionParameters(host=rv.RABBITMQ_LOCAL_HOSTNAME,port=rv.RABBITMQ_PORT)
        )
        self._chanel = self._connection.channel()
        self.queue = queue
        self.routing_key = routing_key if routing_key else self.queue
        self.exchange = exchange
        if queue:
            self._chanel.queue_declare(queue=self.queue,durable=True)

    def publish(self,message):
        self._chanel.basic_publish(
            exchange=self.exchange,
            routing_key=self.routing_key,
            body=message
        )
        print(f"Published Message {message}")
        rv.VAR += 1 