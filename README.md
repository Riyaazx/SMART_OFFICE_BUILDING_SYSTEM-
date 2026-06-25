# SMART OFFICE BUILDING SYSTEM (AASSN)

An IoT-based smart office prototype that simulates automated temperature control, door monitoring, lighting management, window-shade control and CCTV motion detection.

The system uses Python, MQTT, Kivy and OpenCV to demonstrate communication between smart-office sensors, backend services and a graphical dashboard.

## Project Overview

The Smart Office IoT System was developed as a university project to demonstrate Internet of Things concepts, sensor simulation, publish-and-subscribe communication and system integration.

Multiple Python modules simulate office sensors and publish status updates through MQTT. A Kivy dashboard provides an interface for monitoring the different smart-office components.

The CCTV module uses computer vision to identify movement through a connected camera and publish a motion alert.

## Main Features

* Temperature monitoring and automated control
* Door status monitoring
* Motion-based lighting control
* Automated window-shade management
* CCTV motion detection using OpenCV
* MQTT communication between system components
* Kivy graphical dashboard
* Optional Pushover motion notifications
* Simulated smart-office sensor data
* Independent backend sensor modules

## Technology Stack

* Python
* Kivy
* MQTT
* Eclipse Paho MQTT
* HiveMQ public broker
* OpenCV
* Requests
* Pushover API integration

## Project Structure

The repository contains two main folders.

### `SmartOffice`

Contains the standalone backend modules:

* `temp_control.py`
* `Door_sensor.py`
* `Light_sensor.py`
* `window_sensor.py`
* `CCTV_detection.py`
* `main.py`

The `main.py` file launches the temperature, door, lighting and window sensor scripts as separate processes.

### `smartofficeAPP`

Contains the integrated application version:

* Kivy graphical interface
* Backend sensor modules
* MQTT communication
* CCTV motion detection
* Smart-office background image
* Application launcher

## MQTT Communication

The prototype uses the public HiveMQ MQTT broker:

* Broker: `broker.hivemq.com`
* Port: `1883`

The sensors publish information to MQTT topics so that the different system components can communicate independently.

Because this is a public broker, confidential or personally identifiable information should not be published through the project topics.

## Installation

### 1. Download the project

Clone or download this repository to your computer.

### 2. Open the project directory

Navigate to the downloaded project folder.

### 3. Install the dependencies

Run:

`pip install -r requirements.txt`

The required packages are:

* Kivy
* paho-mqtt 1.6.1
* opencv-python
* requests

## Running the Application

### Run the Kivy dashboard

Open the `smartofficeAPP` folder and run:

`python UIfile.py`

### Demo Login

Use the following demonstration credentials:

* Username: `AASSN`
* Password: `AASSN`

These credentials are included only for demonstrating the university prototype. They are not intended to represent secure production authentication.

### Run the sensor system

In a separate terminal inside the same folder, run:

`python main.py`

This launches the temperature, door, lighting and window sensor scripts.

The launcher currently uses the `python3` command. On Windows systems where `python3` is unavailable, change the `pythontype` value in `main.py` from `python3` to `python`.

The sensor scripts can also be run individually.

### Run CCTV motion detection

Run:

`python CCTV_detection.py`

The CCTV module requires access to the computer’s default camera.

Press the `E` key to close the camera window.

## CCTV Motion Detection

The CCTV module:

1. Opens the default camera.
2. Compares consecutive video frames.
3. Detects significant movement.
4. Draws a rectangle around detected motion.
5. Saves a temporary image.
6. Publishes an MQTT motion alert.
7. Supports an optional Pushover notification.
8. Deletes the temporary image after processing.

## Demo Pushover Configuration

The Pushover values included in the source code are non-functional demonstration placeholders:

* `DEMO_PUSHOVER_USER_KEY`
* `DEMO_PUSHOVER_API_TOKEN`

They are not connected to a live Pushover account.

To enable push notifications, users must replace the placeholders with their own valid private credentials.

Real API credentials should not be committed to a public repository.

The camera motion-detection and MQTT-alert features can operate independently of the Pushover notification service.

## Academic Context

This project demonstrates:

* Internet of Things concepts
* Publish-and-subscribe communication
* MQTT messaging
* Sensor simulation
* Event-driven programming
* Backend development
* Graphical interface development
* Computer-vision-based monitoring
* Software integration and testing

## Current Limitations

* Sensor values are simulated rather than collected from physical IoT devices.
* The system uses a public MQTT broker.
* Dashboard authentication is demonstration-only.
* CCTV detection depends on local camera availability and permissions.
* Pushover notifications require valid user-provided credentials.
* The launcher may require a small Python command adjustment depending on the operating system.
* The project is an educational prototype rather than a production system.

## Future Improvements

* Connect physical IoT sensors
* Add secure user authentication
* Store private credentials using environment variables
* Use a private authenticated MQTT broker
* Store historical sensor readings
* Add live charts and analytics
* Create configurable automation rules
* Improve motion-detection accuracy
* Add email or mobile notifications
* Package the application for easier installation

## Project Status

Completed university prototype maintained as part of a technical portfolio.
