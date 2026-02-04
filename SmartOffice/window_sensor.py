import paho.mqtt.client as mqtt
import random
import time
from datetime import date, datetime
import json

# define client
client = mqtt.Client("humidity")

# connect to the broker on an appropriate port
client.connect("broker.hivemq.com", 1883)

# infinite loop to generate data from fake sensor devices
while True:
    # Generate random humidity levels for inside and outside
    inside_humidity = random.randint(0, 100)  # Random humidity inside the room
    outside_humidity = random.randint(0, 100) # Random humidity outside the room

    # Generate random temperature values for inside and outside
    inside_temp = random.uniform(-10, 40)     # Random temperature inside the room
    outside_temp = random.uniform(-10, 40)    # Random temperature outside the room

    # Determine the status of the window shades based on humidity comparison
    if inside_humidity > outside_humidity:
        shades_status = "closed"
    else:
        shades_status = "open"

    # Get the current date and time
    day = date.today()  # Current date
    clock = datetime.now()  # Current time
    time_time = datetime.time(clock) # Exact time stamp

    # Store all data into a dictionary
    data = {
        "inside_humidity": inside_humidity,
        "outside_humidity": outside_humidity,
        "inside_temp": inside_temp,
        "outside_temp": outside_temp,
        "shades_status": shades_status,
        "date": str(day),
        "time": str(time_time)
    }

    # Encode dictionary 'data' into JSON format to send it through topic
    data_encoded = json.dumps(data)

    # Publish data to topics and print
    client.publish("office/humidity_sensor", data_encoded)

    # Print message with data, time and date to check if it is published
    print(f"Just published: inside_humidity- {inside_humidity}  outside_humidity- {outside_humidity}")
    print(f"inside_temp- {inside_temp:.2f}; outside_temp- {outside_temp:.2f}")
    print(f"shades_status- {shades_status}; ")
    print(f"date- {day}; time- {time_time} to topic: 'office/humidity_sensor'\n")
    
    # Publish new entry every 5 seconds
    time.sleep(5)
