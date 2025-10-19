# analyzer.py
import pika
import json
from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app import models
from datetime import datetime, timedelta

RABBITMQ_URL = "your_rabbitmq_url"
QUEUE_NAME = "diesel_movement"

# Инициализируем RabbitMQ
def init_rabbitmq():
    connection = pika.BlockingConnection(pika.URLParameters(RABBITMQ_URL))
    channel = connection.channel()
    channel.queue_declare(queue=QUEUE_NAME, exclusive=False)
    return connection, channel

def calculate_average_time(db, diesel_id):
    events = db.query(models.Event).filter(models.Event.diesel_id == diesel_id).order_by(models.Event.timestamp).all()
    if len(events) < 2:
        return None
    total_time = 0
    count = 0
    for i in range(1, len(events)):
        total_time += (events[i].timestamp - events[i-1].timestamp).total_seconds()
        count += 1
    return total_time / count if count > 0 else None

def callback(ch, method, properties, body):
    message = json.loads(body)
    diesel_id = message['diesel_id']
    point_id = message['point_id']
    timestamp = datetime.fromisoformat(message['timestamp'])

    db = SessionLocal()
    try:
        db_event = models.Event(diesel_id=diesel_id, point_id=point_id, timestamp=timestamp)
        db.add(db_event)
        db.commit()

        average_time = calculate_average_time(db, diesel_id)
        if average_time:
            prediction = timestamp + timedelta(seconds=average_time)
            db_analysis = models.Analysis(diesel_id=diesel_id, average_time=average_time, predicted_arrival=prediction)
            db.add(db_analysis)
            db.commit()
            db.refresh(db_analysis)
            print(f"Analysis stored in DB: {db_analysis}")
        else:
            print("Not enough data for analysis")
    except Exception as e:
        db.rollback()
        print(f"Error storing event: {e}")
    finally:
        db.close()

def consume_messages():
    connection, channel = init_rabbitmq()
    channel.basic_consume(queue=QUEUE_NAME, on_message_callback=callback, auto_ack=True)
    print('Waiting for messages...')
    channel.start_consuming()

if __name__ == "__main__":
    consume_messages()
