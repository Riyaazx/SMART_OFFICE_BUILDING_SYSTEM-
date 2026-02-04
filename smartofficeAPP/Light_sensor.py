import paho.mqtt.client as mqtt
from datetime import datetime
import time
import random

#MQTT settings
broker = "broker.hivemq.com"
port = 1883
motion_topic = "smart building motion sensor"
light_topic = "smart building light sensor"

#light status
light_on = False

#motion detection timing
last_motion_time = None
no_motion_timeout = 300 

#the callback for when the client receives a response from the server
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Connected to MQTT broker")
        client.subscribe(motion_topic)
    else:
        print(f"Failed to connect, return code {rc}")

#the callback for when a PUBLISH message is received from the server
def on_message(client, userdata, msg):
    global last_motion_time, light_on
    now = datetime.now().strftime("Date : "+"%Y-%m-%d"+ ", Time : " + "%H:%M:%S")
    payload = msg.payload.decode('utf-8')

    if msg.topic == motion_topic:
        if payload == "yes":
            print(f"{now} \nMotion detected: YES \nturning lights on\n")
            last_motion_time = time.time()
            if not light_on:
                light_on = True
                publish_light_status(client, "ON")
        elif payload == "no":
            print(f"{now} \nMotion detected: NO \nturning lights off in 5 minutes\n")

def publish_light_status(client, status):
    now = datetime.now().strftime("Date : "+"%Y-%m-%d"+ ", Time : " + "%H:%M:%S")
    print(f"{now} \nLight is {status}\n")
    client.publish(light_topic, status)

def check_motion_timeout(client):
    global light_on
    if light_on and last_motion_time and (time.time() - last_motion_time > no_motion_timeout):
        light_on = False
        publish_light_status(client, "OFF")

def simulate_motion_event(client):
    motions = ["yes", "no"]
    random_motion = random.choice(motions)
    client.publish(motion_topic, random_motion)

#initialize the MQTT client
client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

client.connect(broker, port, 60)

#mainloop
client.loop_start()
try:
    while True:
        simulate_motion_event(client)
        check_motion_timeout(client)
        time.sleep(5)
except KeyboardInterrupt:
    print("Exiting...")
    client.disconnect()
    client.loop_stop()
