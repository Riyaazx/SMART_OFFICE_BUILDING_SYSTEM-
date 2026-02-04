import paho.mqtt.client as mqtt
import json
import random
import os
import sys
import datetime as dt
from datetime import date, datetime
import time

# MQTT broker details
options = dict()
broker = "broker.hivemq.com"  # MQTT broker address
port = 1883  # MQTT broker port

username = ""
password = ""
cname = ""
Topics = ["office/cmnd/111111/power/ON", "office/cmnd/222222/power/ON","office/cmnd/111111/power/OFF", "office/cmnd/222222/power/OFF"]  # Command topics

Topic = "office/temperature/data"  # Topic for temperature data
cmnd_topic = "office/cmnd/#"  # Command wildcard topic
response_topic = "office/response/"  # Response topic prefix
connected_topic = "office/connected/"  # Connected topic prefix
status_topic = "office/status/"  # Status topic prefix
keepalive = 120  # Keepalive interval in seconds
states = ["ON", "OFF"]  # Possible states
device_name = ["111111", "222222"]  # Device IDs
device_friendly_name = ["Meeting Room Airconditioner", "Meeting Room Heating System"]  # Device friendly names
device_backup_name = ""  # Backup device name, initially empty
group_names = ["Air Conditioner", "Central-Air Conditioner", "Heating System", "Central-Heating System"]  # Group names

QOS0 = 0  # Quality of Service level 0

mqttclient_log = False  # MQTT client logging flag

# Function to round the seconds from time to the nearest second
def roundSeconds(obj: dt.datetime) -> dt.datetime:
    if obj.microsecond >= 500_000:
        obj += dt.timedelta(seconds=1)
    return obj.replace(microsecond=0)

day = date.today()  # Get today's date
clock = roundSeconds(datetime.now())  # Get current time, rounded to nearest second
time_time = roundSeconds(datetime.time(clock))  # Extract time, rounded to nearest second

# Function to simulate temperature reading
def read_temperature():
    # Simulate temperature reading between -10°C to 35°C
    return round(random.uniform(-10, 35), 2)

# Function to log MQTT activity
def on_log(client, userdata, level, buf):  
    print("Log: ", buf)

# Function to handle messages received
def on_message(client, userdata, msg):
    m_decode = str(msg.payload.decode("utf-8", "ignore"))  # Decode message payload
    temperature_data = json.loads(msg.payload.decode())  # Parse JSON payload
    temperature = temperature_data["temperature"]  # Extract temperature
    print("Received Room Temperature:", temperature, "°C")
    if temperature > 25:
        print("Temperature is high.")
        topic = Topics[0]  # High temperature command topic
    elif temperature < 15:
        print("Temperature is low.")
        topic = Topics[1]  # Low temperature command topic
    else:
        print("Temperature is normal.")
        topic = random.choice(Topics[2:])  # Normal temperature command topic

    message_handler(client, topic, m_decode)  # Handle message

# Function to handle message based on topic
def message_handler(client, topic, msg):
    topics = topic.split("/")
    topic_len = len(topics)
    print("In message handler")
    if topics[1] == "cmnd":
        sensor_name = topics[2]
        print("Command for device", sensor_name)
        ret = check_name(sensor_name)
        if not ret:
            return
        if topic_len == 4 and topics[2] == "111111":
            command_value = topics[3].upper()
            print("Command value for Air Conditioner sensor is", command_value)
            do_command("power", sensor_name, command_value)
        if topic_len == 4 and topics[2] == "222222":
            command_value = topics[3].upper()
            print("Command value for Heating System sensor is", command_value)
            do_command("power", sensor_name, command_value)
        if topic_len == 5 and topics[2] == "111111":
            command_value = topics[4]
            print("Command value for Air Conditioner sensor is", command_value)
            command = topics[3]
            print("Command is", command)
            do_command(command, sensor_name, command_value)
        if topic_len == 5 and topics[2] == "222222":
            command_value = topics[4]
            print("Command value for Heating System sensor is", command_value)
            command = topics[3]
            print("Command is", command)
            do_command(command, sensor_name, command_value)

# Function to update status of the device
def update_status(client, sensor_name, command_value):
    client.sensor_status_old = client.sensor_status  # Save old status
    client.sensor_status = command_value  # Update status
    topic = status_topic + sensor_name  # Construct status topic
    client.publish(topic, command_value)  # Publish status
    change_name(sensor_name, command_value)  # Change device name if needed
    return True

# Function to send response back to the device
def send_response(client, sensor_name, command):
    topic = response_topic + sensor_name  # Construct response topic
    client.publish(topic, command)  # Publish response

# Function to check if the sensor name is valid
def check_name(sensor_name):
    match_flag = False
    if sensor_name == device_name[0] or sensor_name == device_name[1] or sensor_name == device_friendly_name[0] or sensor_name == device_friendly_name[1]:
        print("Sensor name match")
        match_flag = True
    if sensor_name == device_backup_name:
        print("Backup sensor name match")
        match_flag = True
    for i in range(len(group_names)):
        if sensor_name == group_names[i]:
            print("Sensor group name match " + sensor_name)
            match_flag = True
            break
    return match_flag

# Function to execute command on the device
def do_command(sensor_cmd, sensor_name, command_value):
    print("Check command " + sensor_cmd)
    status(sensor_name, command_value)  # Update status
    if sensor_cmd in commands:
        commands[sensor_cmd](sensor_name, command_value)  # Execute command
    return

# Function to set power state of the device
def power(sensor_name, command_value):
    print("Setting Power")
    if command_value.upper() == client.states[0] or command_value.upper() == client.states[1]:
        update_status(client, sensor_name, command_value)  # Update status
        send_response(client, sensor_name, command_value)  # Send response
    return

# Function to get the status of the device (Dummy function)
def status(sensor_name, command_value):
    print("Getting Status")
    return

# Function to change the name of the device
def change_name(sensor_name, command_value):
    global device_friendly_name
    if sensor_name == device_name[0] or sensor_name == device_friendly_name[0]:
        print("Changing name to " + device_friendly_name[0]+"\n")
        send_response(client, sensor_name, command_value)  # Send response
    if sensor_name == device_name[1] or sensor_name == device_friendly_name[1]:
        print("Changing name to " + device_friendly_name[1]+"\n")
        send_response(client, sensor_name, command_value)  # Send response

# Function to handle connection to the broker
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        client.connected_flag = True  # Set connected flag
        client.publish(connected_topic, 1, retain=True)  # Publish connected status
        client.subscribe(cmnd_topic)  # Subscribe to command topic
    else:
        client.bad_connection_flag = True  # Set bad connection flag

# Function to handle disconnection from the broker
def on_disconnect(client, userdata, rc):
    client.connected_flag = False  # Unset connected flag
    client.disconnect_flag = True  # Set disconnect flag

# Function to initialize client object
def Initialise_client_object():
    mqtt.Client.last_pub_time = time.time()
    mqtt.Client.running_loop = False
    mqtt.Client.states = states
    mqtt.Client.subscribe_flag = False
    mqtt.Client.sensor_status = states[1]
    mqtt.Client.sensor_status_old = None
    mqtt.Client.bad_connection_flag = False
    mqtt.Client.connected_flag = False
    mqtt.Client.disconnect_flag = False

# Function to initialize clients
def Initialise_clients(cname):
    client = mqtt.Client(cname)  # Create client instance
    if mqttclient_log:  # Enable MQTT client logging if set
        client.on_log = on_log
    client.on_connect = on_connect  # Attach on_connect callback
    client.on_message = on_message  # Attach on_message callback
    client.on_disconnect = on_disconnect  # Attach on_disconnect callback
    return client

# Main function to publish temperature
def publish_temperature(client):
    while True:
        temperature = read_temperature()  # Read temperature
        message = {"temperature": temperature}
        client.publish(Topic, json.dumps(message))  # Publish temperature data
        print("")
        print("Temperature Published:", temperature, "°C ; Date - " + str(day) + "; Time - " + str(time_time) + " To Topic : " + Topic)
        time.sleep(5)  # Publish temperature every 5 seconds 

# Command dictionary
commands = {"power": power, "change_name": change_name, "status": status}

if __name__ == "__main__":
    r = random.randrange(1, 10000)
    cname = "sensor-" + str(r)
    device_backup_name = cname  # Set backup name
    connected_topic = connected_topic + cname  # Update connected topic

    Initialise_client_object()  # Initialize client object
    client = Initialise_clients(cname)  # Create and initialize client

    if username != "":
        client.username_pw_set(username, password)  # Set username and password if provided

    client.will_set(connected_topic, 0, qos=0, retain=True)  # Set last will message

    print("Connecting to broker")
    run_flag = True

    try:
        client.connect(broker, port, keepalive)  # Connect to broker
    except:
        print("Connection failed, so quitting")
        run_flag = False

    client.loop_start()  # Start loop

    while not client.connected_flag and run_flag:
        print("Waiting for connect")
        time.sleep(0.5)

    client.subscribe(Topic)  # Subscribe to temperature topic
    client.message_callback_add(Topic, on_message)  # Add callback for temperature messages

    try:
        print("Starting main loop")
        publish_temperature(client)  # Start publishing temperature
    except KeyboardInterrupt:
        print("Interrupted by keyboard")

    client.disconnect()  # Disconnect client
    time.sleep(2)
    client.loop_stop()  # Stop loop
    time.sleep(1)
