import paho.mqtt.client as mqtt
import time
from datetime import date, datetime

# MQTT Broker details
broker = 'broker.hivemq.com'  # Change to your broker
port = 1883
topic = "office/door/status"

# Create MQTT clients for the publisher and subscriber
publisher_client = mqtt.Client()
subscriber_client = mqtt.Client()

def connect_publisher():
    # Connects the publisher client to the MQTT broker and sets up callbacks.
    def on_connect(client, userdata, flags, rc):
        if rc == 0:
            print("Publisher connected to MQTT Broker!")
        else:
            print("Publisher failed to connect, return code %d\n", rc)
        
    publisher_client.on_connect = on_connect
    # Connect to the MQTT broker
    publisher_client.connect(broker, port)
    return publisher_client

def connect_subscriber():
    # Connects the subscriber client to the MQTT broker, subscribes to the topic, and sets up callbacks.
    def on_connect(client, userdata, flags, rc):
        if rc == 0:
            print("Subscriber connected to MQTT Broker!")
            client.subscribe(topic)
        else:
            print("Subscriber failed to connect, return code %d\n", rc)

    def on_message(client, userdata, msg):
        # Decode the message payload
        door_status = msg.payload.decode()
        # Get the current date and time
        day = date.today()
        clock = datetime.now()
        time_time = datetime.time(clock)  # The exact time stamp
        # Print the timestamp and received message
        print("Just published day- " + str(day) + " time- " + str(time_time))
        print(f"Received {door_status} from {msg.topic} topic")
        # Handle the received door status
        if door_status == "open":
            print("Door is open! Taking action...\n")
        elif door_status == "closed":
            print("Door is closed! Taking action...\n")
            

    # Assign the on_connect and on_message callback functions
    subscriber_client.on_connect = on_connect
    subscriber_client.on_message = on_message
    # Connect to the MQTT broker
    subscriber_client.connect(broker, port)
    return subscriber_client

def publish(client):
    while True:
        # Simulate door status alternating between 'open' and 'closed'
        door_status = "open" if time.time() % 10 < 5 else "closed"
        result = client.publish(topic, door_status)
        status = result[0]
        if status == 0:
            print(f"Sent {door_status} to topic {topic}")
        else:
            print(f"Failed to send message to topic {topic}")
        # Wait for 5 second before publishing the next message
        time.sleep(5)

if __name__ == '__main__':
    # Connect the publisher and subscriber clients to the MQTT broker
    connect_publisher()
    connect_subscriber()
    
    # Start the network loops for both clients in the background
    publisher_client.loop_start()
    subscriber_client.loop_start()

    # Run the publish loop to send messages
    publish(publisher_client)
    
    # Stop the network loops for both clients 
    publisher_client.loop_stop()
    subscriber_client.loop_stop()
