# simulator.py
import time
from datetime import datetime
import json
import random
from app.rabbitmq import RabbitMQClient

print("Starting simulator...") 

POINTS = [1, 2, 3, 2, 4, 2, 3, 2, 1] 
QUEUE_NAME = "diesel_movement"

def simulate_diesel_movement():
    print("Initializing RabbitMQClient...") 
    rabbitmq = RabbitMQClient(queue_name=QUEUE_NAME)
    current_point_index = 0

    while True:
        print("Simulating movement...") 
        diesel_id = 1 
        point_id = POINTS[current_point_index]
        timestamp = datetime.utcnow().isoformat()

        event = {
            "diesel_id": diesel_id,
            "point_id": point_id,
            "timestamp": timestamp
        }

        rabbitmq.publish(json.dumps(event))
        print(f"Published event: {event}")

        sleep_time = random.randint(5, 15) 
        time.sleep(sleep_time) 

        current_point_index += 1
        if current_point_index == len(POINTS):
            current_point_index = 0 

if __name__ == "__main__":
    simulate_diesel_movement()
