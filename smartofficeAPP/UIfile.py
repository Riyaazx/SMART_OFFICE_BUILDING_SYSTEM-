import kivy
from kivy.clock import Clock
import paho.mqtt.client as mqtt
import random
import datetime as dt
from datetime import date, datetime
import time
import json
from kivy.app import App
from kivy.graphics import Color, Rectangle
from kivy.uix.gridlayout import GridLayout
from kivy.uix.image import Image
from kivy.uix.widget import Widget
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.slider import Slider

class MyWidget(Widget):
    def __init__(self, **kwargs):
        super(Widget, self).__init__(**kwargs)
        self.bg_image = Image(source='smart_office.jpg', allow_stretch=True)
        self.bg_image.size = self.size
        self.add_widget(self.bg_image)

class LoginScreen(Screen):
    def __init__(self, **kwargs):
        super(Screen, self).__init__(**kwargs)
        self.bg_image = Image(source='smart_office.jpg', allow_stretch=True)
        self.bg_image.size = self.size
        self.add_widget(self.bg_image)
        layout = BoxLayout(orientation='vertical', pos_hint={'center_x': 0.5, 'center_y': 0.5})
        title_box = BoxLayout(orientation='vertical', size_hint=(1, 0.2))
        title_label = Label(text="SMART OFFICE BUILDING SYSTEM", font_size=120, halign='center', markup=True, bold=True, color=(0, 0, 0, 1))
        title_label.canvas.before.clear()
        with title_label.canvas.before:
            Color(0, 0, 0, 1)
            Rectangle(pos=title_label.pos, size=title_label.size)
        title_box.add_widget(title_label)
        layout.add_widget(title_box)
        layout.add_widget(Label(text="", size_hint=(1, 0.1)))  
        credential_box = BoxLayout(orientation='vertical', size_hint=(0.5, 0.5), pos_hint={'center_x': 0.5, 'center_y': 0.5})
        username_layout = BoxLayout(orientation='horizontal', size_hint=(1, 0.2))
        username_label = Label(text="USERNAME:", font_size=90, bold=True, color=(0, 0, 0, 1), size_hint=(0.3, None), height=80,halign='center',valign='middle')
        self.username = TextInput(multiline=False, write_tab=False, size_hint=(0.5, None), height=80, font_size=60)
        username_layout.add_widget(username_label)
        username_layout.add_widget(self.username)
        credential_box.add_widget(username_layout)
        password_layout = BoxLayout(orientation='horizontal', size_hint=(1, 0.2))
        password_label = Label(text="PASSWORD:", font_size=90, bold=True, color=(0, 0, 0, 1), size_hint=(0.3, None), height=80, halign='center',valign='middle')
        self.password = TextInput(multiline=False, write_tab=False, password=True, size_hint=(0.5, None), height=80, font_size=60)
        password_layout.add_widget(password_label)
        password_layout.add_widget(self.password)
        credential_box.add_widget(password_layout)
        layout.add_widget(credential_box)
        button_layout = BoxLayout(orientation='horizontal', size_hint=(1, 0.1))
        button_layout.add_widget(Widget())  # blank widget to the left
        self.connect = Button(text="LOGIN", size_hint=(0.5, None), height=100, font_size=80, bold=True, color=(0, 0, 0, 1))
        self.connect.bind(on_press=self.loginBtn)
        button_layout.add_widget(self.connect)
        button_layout.add_widget(Widget())  # blank widget to the right
        layout.add_widget(button_layout)
        self.add_widget(layout)

    def loginBtn(self, instance):
        username = self.username.text
        password = self.password.text
        if username == "AASSN" and password == "AASSN":
            print("Login successful!")
            self.manager.current = 'main'
        else:
            print("Invalid username or password")


class MainScreen(Screen):
    def __init__(self, **kwargs):
        super(Screen, self).__init__(**kwargs)
        self.layout = BoxLayout(orientation='vertical')
        self.add_widget(self.layout)

        self.main_status_label = Label(text='Smart Office Building System', halign='center', valign='top', bold=True, font_size=110)
        with self.main_status_label.canvas.before:
            Color(0.5, 0.5, 0.5, 1)  # Grey color
            self.main_status_label.rect = Rectangle(size=(self.main_status_label.width, 10), pos=(self.main_status_label.x, self.main_status_label.y + self.main_status_label.height - 10))
        self.main_status_label.bind(size=lambda x, y: setattr(self.main_status_label.rect, 'size', (y[0], 10)))
        self.main_status_label.bind(pos=lambda x, y: setattr(self.main_status_label.rect, 'pos', (y[0], y[1])))
        self.layout.add_widget(self.main_status_label)

        self.main_control_layout = GridLayout(cols=1, spacing=1, padding=10, size_hint_y=3.5)
        with self.main_control_layout.canvas.before:
            Color(0, 0, 0, 1)  # Black color
            self.main_control_layout.rect = Rectangle(size=self.main_control_layout.size, pos=self.main_control_layout.pos)
        self.main_control_layout.bind(size=lambda x, y: setattr(self.main_control_layout.rect, 'size', y))
        self.main_control_layout.bind(pos=lambda x, y: setattr(self.main_control_layout.rect, 'pos', y))

        # Temperature Control
        temp_control_layout = BoxLayout(orientation='horizontal')
        temp_control_label = Label(text='Temperature Controlled Heating/Cooling System:', font_size=100, bold=True)
        temp_control_layout.add_widget(temp_control_label)
        self.main_control_layout.add_widget(temp_control_layout)
        self.temp_control_button = Button(text='Open', font_size=70, size_hint=(None, None), size=(170, 120))
        self.temp_control_button.bind(on_press=self.temp_controlBtn)
        temp_control_button_layout = BoxLayout(orientation='horizontal')
        temp_control_button_layout.add_widget(Widget())  # blank widget to the left
        temp_control_button_layout.add_widget(self.temp_control_button)
        temp_control_button_layout.add_widget(Widget())  # blank widget to the right
        self.main_control_layout.add_widget(temp_control_button_layout)
        
        # Door Sensor
        door_sensor_layout = BoxLayout(orientation='horizontal')
        door_sensor_label = Label(text='Automated Door System:', bold=True, font_size=100)
        door_sensor_layout.add_widget(door_sensor_label)
        self.main_control_layout.add_widget(door_sensor_layout)
        self.door_sensor_button = Button(text='Open', font_size=70, size_hint=(None, None), size=(170, 120))
        self.door_sensor_button.bind(on_press=self.door_sensorBtn)
        door_sensor_button_layout = BoxLayout(orientation='horizontal')
        door_sensor_button_layout.add_widget(Widget())  # blank widget to the left
        door_sensor_button_layout.add_widget(self.door_sensor_button)
        door_sensor_button_layout.add_widget(Widget())  # blank widget to the right
        self.main_control_layout.add_widget(door_sensor_button_layout)

        # Light Sensor
        light_sensor_layout = BoxLayout(orientation='horizontal')
        light_sensor_label = Label(text='Automated Lighting System:', bold=True, font_size=100)
        light_sensor_layout.add_widget(light_sensor_label)
        self.main_control_layout.add_widget(light_sensor_layout)
        self.light_sensor_button = Button(text='Open', font_size=70, size_hint=(None, None), size=(170, 120))
        self.light_sensor_button.bind(on_press=self.light_sensorBtn)
        light_sensor_button_layout = BoxLayout(orientation='horizontal')
        light_sensor_button_layout.add_widget(Widget())  # blank widget to the left
        light_sensor_button_layout.add_widget(self.light_sensor_button)
        light_sensor_button_layout.add_widget(Widget())  # blank widget to the right
        self.main_control_layout.add_widget(light_sensor_button_layout)

        # Window Sensor
        window_sensor_layout = BoxLayout(orientation='horizontal')
        window_sensor_label = Label(text='Automated Window Shades:', bold=True, font_size=100)
        window_sensor_layout.add_widget(window_sensor_label)
        self.main_control_layout.add_widget(window_sensor_layout)
        self.window_sensor_button = Button(text='Open', font_size=70, size_hint=(None, None), size=(170, 120))
        self.window_sensor_button.bind(on_press=self.window_sensorBtn)
        window_sensor_button_layout = BoxLayout(orientation='horizontal')
        window_sensor_button_layout.add_widget(Widget())  # blank widget to the left
        window_sensor_button_layout.add_widget(self.window_sensor_button)
        window_sensor_button_layout.add_widget(Widget())  # blank widget to the right
        self.main_control_layout.add_widget(window_sensor_button_layout)

        self.layout.add_widget(self.main_control_layout)


    def temp_controlBtn(self, instance):
        self.manager.current = 'temp_control'

    def door_sensorBtn(self, instance):
        self.manager.current = 'door_sensor'

    def light_sensorBtn(self, instance):
        self.manager.current = 'light_sensor'

    def window_sensorBtn(self, instance):
        self.manager.current = 'window_sensor'

class TempControlScreen(Screen):
    def __init__(self, **kwargs):
        super(Screen, self).__init__(**kwargs)
        self.layout = BoxLayout(orientation='vertical')
        self.add_widget(self.layout)

        self.temp_status_label = Label(text='Temperature Controlled Heating/Cooling System', halign='center', valign='top', bold=True, font_size=110)
        with self.temp_status_label.canvas.before:
            Color(0.5, 0.5, 0.5, 1)  # Grey color
            self.temp_status_label.rect = Rectangle(size=(self.temp_status_label.width, 10), pos=(self.temp_status_label.x, self.temp_status_label.y + self.temp_status_label.height - 10))
        self.temp_status_label.bind(size=lambda x, y: setattr(self.temp_status_label.rect, 'size', (y[0], 10)))
        self.temp_status_label.bind(pos=lambda x, y: setattr(self.temp_status_label.rect, 'pos', (y[0], y[1])))
        self.layout.add_widget(self.temp_status_label)

        self.temp_control_layout = GridLayout(cols=2, spacing=1, padding=10, size_hint_y=1.5)
        with self.temp_control_layout.canvas.before:
            Color(0, 0, 0, 1)  # Black color
            self.temp_control_layout.rect = Rectangle(size=self.temp_control_layout.size, pos=self.temp_control_layout.pos)
        self.temp_control_layout.bind(size=lambda x, y: setattr(self.temp_control_layout.rect, 'size', y))
        self.temp_control_layout.bind(pos=lambda x, y: setattr(self.temp_control_layout.rect, 'pos', y))

        # Temperature Status
        temp_status_label = Label(text='Temperature: ', bold=True, font_size=90,)
        with temp_status_label.canvas.before:
            Color(0.5, 0.5, 0.5, 1)  # Grey color
            temp_status_label.rect = Rectangle(size=(temp_status_label.width, 2), pos=(temp_status_label.x, temp_status_label.y + temp_status_label.height))
        temp_status_label.bind(size=lambda x, y: setattr(temp_status_label.rect, 'size', (y[0], 2)))
        temp_status_label.bind(pos=lambda x, y: setattr(temp_status_label.rect, 'pos', (y[0], y[1])))
        self.temp_control_layout.add_widget(temp_status_label)
        self.temp_status_value = Label(text='', font_size=90)
        with self.temp_status_value.canvas.before:
            Color(0.5, 0.5, 0.5, 1)  # Grey color
            self.temp_status_value.rect = Rectangle(size=(self.temp_status_value.width, 2), pos=(self.temp_status_value.x, self.temp_status_value.y + self.temp_status_value.height))
        self.temp_status_value.bind(size=lambda x, y: setattr(self.temp_status_value.rect, 'size', (y[0], 2)))
        self.temp_status_value.bind(pos=lambda x, y: setattr(self.temp_status_value.rect, 'pos', (y[0], y[1])))
        self.temp_control_layout.add_widget(self.temp_status_value)

        # Air Conditioning Status
        ac_status_label = Label(text='Air Conditioning: ', bold=True, font_size=90)
        with ac_status_label.canvas.before:
            Color(0.5, 0.5, 0.5, 1)  # Grey color
            ac_status_label.rect = Rectangle(size=(ac_status_label.width, 2), pos=(ac_status_label.x, ac_status_label.y + ac_status_label.height))
        ac_status_label.bind(size=lambda x, y: setattr(ac_status_label.rect, 'size', (y[0], 2)))
        ac_status_label.bind(pos=lambda x, y: setattr(ac_status_label.rect, 'pos', (y[0], y[1])))
        self.temp_control_layout.add_widget(ac_status_label)
        self.ac_status_value = Label(text='', font_size=90)
        with self.ac_status_value.canvas.before:
            Color(0.5, 0.5, 0.5, 1)  # Grey color
            self.ac_status_value.rect = Rectangle(size=(self.ac_status_value.width, 2), pos=(self.ac_status_value.x, self.ac_status_value.y + self.ac_status_value.height))
        self.ac_status_value.bind(size=lambda x, y: setattr(self.ac_status_value.rect, 'size', (y[0], 2)))
        self.ac_status_value.bind(pos=lambda x, y: setattr(self.ac_status_value.rect, 'pos', (y[0], y[1])))
        self.temp_control_layout.add_widget(self.ac_status_value)

        # Heating Status
        heating_status_label = Label(text='Heating System: ', bold=True, font_size=90)
        with heating_status_label.canvas.before:
            Color(0.5, 0.5, 0.5, 1)  # Grey color
            heating_status_label.rect = Rectangle(size=(heating_status_label.width, 2), pos=(heating_status_label.x, heating_status_label.y + heating_status_label.height))
        heating_status_label.bind(size=lambda x, y: setattr(heating_status_label.rect, 'size', (y[0], 2)))
        heating_status_label.bind(pos=lambda x, y: setattr(heating_status_label.rect, 'pos', (y[0], y[1])))
        self.temp_control_layout.add_widget(heating_status_label)
        self.heating_status_value = Label(text='', font_size=90)
        with self.heating_status_value.canvas.before:
            Color(0.5, 0.5, 0.5, 1)  # Grey color
            self.heating_status_value.rect = Rectangle(size=(self.heating_status_value.width, 2), pos=(self.heating_status_value.x, self.heating_status_value.y + self.heating_status_value.height))
        self.heating_status_value.bind(size=lambda x, y: setattr(self.heating_status_value.rect, 'size', (y[0], 2)))
        self.heating_status_value.bind(pos=lambda x, y: setattr(self.heating_status_value.rect, 'pos', (y[0], y[1])))
        self.temp_control_layout.add_widget(self.heating_status_value)

        self.layout.add_widget(self.temp_control_layout)

        # Back Button
        back_button = Button(text='Back', font_size=40, size_hint=(None, None), size=(100, 60))
        back_button.bind(on_press=self.backBtn)
        self.layout.add_widget(back_button)
        back_button.pos_hint = {'center_x': 0.5, 'y': 0}
        
        self.client = mqtt.Client()
        self.client.on_connect = self.on_connect
        self.client.on_message = self.on_message
        self.client.connect("broker.hivemq.com", 1883, 120)
        self.client.loop_start()
        self.client.subscribe("office/temperature/data")

        Clock.schedule_interval(self.update_status, 4)
        
    def update_label_color(self, label):
        if label.text == 'ON':
            label.color = (0, 1, 0, 1)  # Green color
        elif label.text == 'OFF':
            label.color = (1, 0, 0, 1)  # Red color

    def on_connect(self, client, userdata, flags, rc):
        if rc == 0:
            client.connected_flag = True
            client.publish("office/connected/", 1, retain=True)
            client.subscribe("office/cmnd/#")
        else:
            client.bad_connection_flag = True

    def on_message(self, client, userdata, msg):
        m_decode = str(msg.payload.decode("utf-8", "ignore"))
        temperature_data = json.loads(msg.payload.decode())
        temperature = round(temperature_data["temperature"], 2)
        print("Received Room Temperature:", temperature, "°C")
        if temperature > 25:
            self.ac_status_value.text = 'ON'
            self.heating_status_value.text = 'OFF'
        elif temperature < 15:
            self.ac_status_value.text = 'OFF'
            self.heating_status_value.text = 'ON'
        else:
            self.ac_status_value.text = 'OFF'
            self.heating_status_value.text = 'OFF'
        self.temp_status_value.text = str(temperature) + '°C'
        
        self.update_label_color(self.ac_status_value)
        self.update_label_color(self.heating_status_value)

    def update_status(self, dt):
        self.client.publish("office/temperature/data", json.dumps({"temperature": random.uniform(-10, 35)}))

    def backBtn(self, instance):
        self.manager.current = 'main'
        
class DoorSensorScreen(Screen):
    def __init__(self, **kwargs):
        super(Screen, self).__init__(**kwargs)
        self.layout = BoxLayout(orientation='vertical')
        self.add_widget(self.layout)

        self.door_status_label = Label(text='Automated Door System', halign='center', valign='top', bold=True, font_size=110)
        with self.door_status_label.canvas.before:
            Color(0.5, 0.5, 0.5, 1)  # Grey color
            self.door_status_label.rect = Rectangle(size=(self.door_status_label.width, 10), pos=(self.door_status_label.x, self.door_status_label.y + self.door_status_label.height - 10))
        self.door_status_label.bind(size=lambda x, y: setattr(self.door_status_label.rect, 'size', (y[0], 10)))
        self.door_status_label.bind(pos=lambda x, y: setattr(self.door_status_label.rect, 'pos', (y[0], y[1])))
        self.layout.add_widget(self.door_status_label)

        self.door_control_layout = GridLayout(cols=2, spacing=1, padding=10, size_hint_y=1.5)
        with self.door_control_layout.canvas.before:
            Color(0, 0, 0, 1)  # Black color
            self.door_control_layout.rect = Rectangle(size=self.door_control_layout.size, pos=self.door_control_layout.pos)
        self.door_control_layout.bind(size=lambda x, y: setattr(self.door_control_layout.rect, 'size', y))
        self.door_control_layout.bind(pos=lambda x, y: setattr(self.door_control_layout.rect, 'pos', y))

        # Door Status
        door_status_label = Label(text='Door Status: ', bold=True, font_size=90)
        with door_status_label.canvas.before:
            Color(0.5, 0.5, 0.5, 1)  # Grey color
            door_status_label.rect = Rectangle(size=(door_status_label.width, 2), pos=(door_status_label.x, door_status_label.y + door_status_label.height))
        door_status_label.bind(size=lambda x, y: setattr(door_status_label.rect, 'size', (y[0], 2)))
        door_status_label.bind(pos=lambda x, y: setattr(door_status_label.rect, 'pos', (y[0], y[1])))
        self.door_control_layout.add_widget(door_status_label)
        self.door_status_value = Label(text='', font_size=90)
        with self.door_status_value.canvas.before:
            Color(0.5, 0.5, 0.5, 1)  # Grey color
            self.door_status_value.rect = Rectangle(size=(self.door_status_value.width, 2), pos=(self.door_status_value.x, self.door_status_value.y + self.door_status_value.height))
        self.door_status_value.bind(size=lambda x, y: setattr(self.door_status_value.rect, 'size', (y[0], 2)))
        self.door_status_value.bind(pos=lambda x, y: setattr(self.door_status_value.rect, 'pos', (y[0], y[1])))
        self.door_control_layout.add_widget(self.door_status_value)

        # Action Status
        action_status_label = Label(text='Action: ', bold=True, font_size=90)
        with action_status_label.canvas.before:
            Color(0.5, 0.5, 0.5, 1)  # Grey color
            action_status_label.rect = Rectangle(size=(action_status_label.width, 2), pos=(action_status_label.x, action_status_label.y + action_status_label.height))
        action_status_label.bind(size=lambda x, y: setattr(action_status_label.rect, 'size', (y[0], 2)))
        action_status_label.bind(pos=lambda x, y: setattr(action_status_label.rect, 'pos', (y[0], y[1])))
        self.door_control_layout.add_widget(action_status_label)
        self.action_status_value = Label(text='', font_size=90)
        with self.action_status_value.canvas.before:
            Color(0.5, 0.5, 0.5, 1)  # Grey color
            self.action_status_value.rect = Rectangle(size=(self.action_status_value.width, 2), pos=(self.action_status_value.x, self.action_status_value.y + self.action_status_value.height))
        self.action_status_value.bind(size=lambda x, y: setattr(self.action_status_value.rect, 'size', (y[0], 2)))
        self.action_status_value.bind(pos=lambda x, y: setattr(self.action_status_value.rect, 'pos', (y[0], y[1])))
        self.door_control_layout.add_widget(self.action_status_value)

        self.layout.add_widget(self.door_control_layout)

        # Back Button
        back_button = Button(text='Back', font_size=40, size_hint=(None, None), size=(100, 60))
        back_button.bind(on_press=self.backBtn)
        self.layout.add_widget(back_button)
        back_button.pos_hint = {'center_x': 0.5, 'y': 0}

        self.client = mqtt.Client()
        self.client.on_connect = self.on_connect
        self.client.on_message = self.on_message
        self.client.connect("broker.hivemq.com", 1883, 120)
        self.client.loop_start()
        self.client.subscribe("office/door/status")

        Clock.schedule_interval(self.update_status, 4)
        
    def update_label_color(self, label):
        if label.text == 'OPEN':
            label.color = (0, 1, 0, 1)  # Green color
        elif label.text == 'CLOSED':
            label.color = (1, 0, 0, 1)  # Red color

    def on_connect(self, client, userdata, flags, rc):
        if rc == 0:
            client.connected_flag = True
            client.publish("office/connected/", 1, retain=True)
            client.subscribe("office/cmnd/#")
        else:
            client.bad_connection_flag = True

    def on_message(self, client, userdata, msg):
        door_status = msg.payload.decode()
        day = date.today()  # date function call
        clock = datetime.now()  # time function calls
        time_time = datetime.time(clock) # The exact time stamp
        print("Just published day- " + str(day) + " time- " + str(time_time))
        print(f"Received {door_status} from {msg.topic} topic")
        if door_status == "open":
            self.door_status_value.text = 'OPEN'
            self.action_status_value.text = 'Door is open! Taking action...'
            print("Door is open! Taking action...")
        elif door_status == "closed":
            self.door_status_value.text = 'CLOSED'
            self.action_status_value.text = 'Door is closed! Taking action...'
            
        self.update_label_color(self.door_status_value)

    def update_status(self, dt):
        door_status = "open" if time.time() % 10 < 5 else "closed"
        self.client.publish("office/door/status", door_status)

    def backBtn(self, instance):
        self.manager.current = 'main'


class LightSensorScreen(Screen):
    def __init__(self, **kwargs):
        super(Screen, self).__init__(**kwargs)
        self.layout = BoxLayout(orientation='vertical')
        self.add_widget(self.layout)

        self.light_status_label = Label(text='Automated Lighting System', halign='center', valign='top', bold=True, font_size=110)
        with self.light_status_label.canvas.before:
            Color(0.5, 0.5, 0.5, 1)  # Grey color
            self.light_status_label.rect = Rectangle(size=(self.light_status_label.width, 10), pos=(self.light_status_label.x, self.light_status_label.y + self.light_status_label.height - 10))
        self.light_status_label.bind(size=lambda x, y: setattr(self.light_status_label.rect, 'size', (y[0], 10)))
        self.light_status_label.bind(pos=lambda x, y: setattr(self.light_status_label.rect, 'pos', (y[0], y[1])))
        self.layout.add_widget(self.light_status_label)

        self.light_control_layout = GridLayout(cols=2, spacing=1, padding=10, size_hint_y=1.5)
        with self.light_control_layout.canvas.before:
            Color(0, 0, 0, 1)  # Black color
            self.light_control_layout.rect = Rectangle(size=self.light_control_layout.size, pos=self.light_control_layout.pos)
        self.light_control_layout.bind(size=lambda x, y: setattr(self.light_control_layout.rect, 'size', y))
        self.light_control_layout.bind(pos=lambda x, y: setattr(self.light_control_layout.rect, 'pos', y))

        # Motion Detected
        motion_detected_label = Label(text='Motion Detected: ', bold=True, font_size=90)
        with motion_detected_label.canvas.before:
            Color(0.5, 0.5, 0.5, 1)  # Grey color
            motion_detected_label.rect = Rectangle(size=(motion_detected_label.width, 2), pos=(motion_detected_label.x, motion_detected_label.y + motion_detected_label.height))
        motion_detected_label.bind(size=lambda x, y: setattr(motion_detected_label.rect, 'size', (y[0], 2)))
        motion_detected_label.bind(pos=lambda x, y: setattr(motion_detected_label.rect, 'pos', (y[0], y[1])))
        self.light_control_layout.add_widget(motion_detected_label)
        self.motion_detected_value = Label(text='', font_size=90)
        with self.motion_detected_value.canvas.before:
            Color(0.5, 0.5, 0.5, 1)  # Grey color
            self.motion_detected_value.rect = Rectangle(size=(self.motion_detected_value.width, 2), pos=(self.motion_detected_value.x, self.motion_detected_value.y + self.motion_detected_value.height))
        self.motion_detected_value.bind(size=lambda x, y: setattr(self.motion_detected_value.rect, 'size', (y[0], 2)))
        self.motion_detected_value.bind(pos=lambda x, y: setattr(self.motion_detected_value.rect, 'pos', (y[0], y[1])))
        self.light_control_layout.add_widget(self.motion_detected_value)

        # Light Status
        light_status_label = Label(text='Light Status: ', bold=True, font_size=90)
        with light_status_label.canvas.before:
            Color(0.5, 0.5, 0.5, 1)  # Grey color
            light_status_label.rect = Rectangle(size=(light_status_label.width, 2), pos=(light_status_label.x, light_status_label.y + light_status_label.height))
        light_status_label.bind(size=lambda x, y: setattr(light_status_label.rect, 'size', (y[0], 2)))
        light_status_label.bind(pos=lambda x, y: setattr(light_status_label.rect, 'pos', (y[0], y[1])))
        self.light_control_layout.add_widget(light_status_label)
        self.light_status_value = Label(text='', font_size=90)
        with self.light_status_value.canvas.before:
            Color(0.5, 0.5, 0.5, 1)  # Grey color
            self.light_status_value.rect = Rectangle(size=(self.light_status_value.width, 2), pos=(self.light_status_value.x, self.light_status_value.y + self.light_status_value.height))
        self.light_status_value.bind(size=lambda x, y: setattr(self.light_status_value.rect, 'size', (y[0], 2)))
        self.light_status_value.bind(pos=lambda x, y: setattr(self.light_status_value.rect, 'pos', (y[0], y[1])))
        self.light_control_layout.add_widget(self.light_status_value)

        self.layout.add_widget(self.light_control_layout)

        # Back Button
        back_button = Button(text='Back', font_size=40, size_hint=(None, None), size=(100, 60))
        back_button.bind(on_press=self.backBtn)
        self.layout.add_widget(back_button)
        back_button.pos_hint = {'center_x': 0.5, 'y': 0}

        self.client = mqtt.Client()
        self.client.on_connect = self.on_connect
        self.client.on_message = self.on_message
        self.client.connect("broker.hivemq.com", 1883, 120)
        self.client.loop_start()
        self.client.subscribe("smart building motion sensor")

        self.light_on = False
        self.last_motion_time = None
        self.no_motion_timeout = 300

        Clock.schedule_interval(self.update_status, 4)
        
    def update_label_color(self, label):
        if label.text == 'ON':
            label.color = (0, 1, 0, 1)  # Green color
        elif label.text == 'OFF':
            label.color = (1, 0, 0, 1)  # Red color

    def on_connect(self, client, userdata, flags, rc):
        if rc == 0:
            client.connected_flag = True
            client.publish("office/connected/", 1, retain=True)
            client.subscribe("office/cmnd/#")
        else:
            client.bad_connection_flag = True

    def on_message(self, client, userdata, msg):
        global last_motion_time, light_on
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        payload = msg.payload.decode('utf-8')

        if msg.topic == "smart building motion sensor":
            if payload == "yes":
                print(f"{now} - Motion detected: Yes, turning lights on")
                self.last_motion_time = time.time()
                if not self.light_on:
                    self.light_on = True
                    self.publish_light_status(client, "ON")
                self.motion_detected_value.text = 'YES'
                self.light_status_value.text = 'ON'
            elif payload == "no":
                print(f"{now} - Motion detected: No, turning lights off in 5 minutes")
                self.publish_light_status(client, "OFF")
                self.motion_detected_value.text = 'NO'
                self.light_status_value.text = 'OFF'
                
            self.update_label_color(self.light_status_value)

    def publish_light_status(self, client, status):
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"{now} - Light is {status}"+"\n")
        client.publish("smart building light sensor", status)
        self.light_status_value.text = f'{status}'

    def check_motion_timeout(self, client):
        if self.light_on and self.last_motion_time and (time.time() - self.last_motion_time > self.no_motion_timeout):
            self.light_on = False
            self.publish_light_status(client, "OFF")

    def update_status(self, dt):
        motions = ["yes", "no"]
        random_motion = random.choice(motions)
        self.client.publish("smart building motion sensor", random_motion)
        self.check_motion_timeout(self.client)

    def backBtn(self, instance):
        self.manager.current = 'main'


class WindowSensorScreen(Screen):
    def __init__(self, **kwargs):
        super(Screen, self).__init__(**kwargs)
        self.layout = BoxLayout(orientation='vertical')
        self.add_widget(self.layout)

        self.window_status_label = Label(text='Automated Window System', halign='center', valign='top', bold=True, font_size=110)
        with self.window_status_label.canvas.before:
            Color(0.5, 0.5, 0.5, 1)  # Grey color
            self.window_status_label.rect = Rectangle(size=(self.window_status_label.width, 10), pos=(self.window_status_label.x, self.window_status_label.y + self.window_status_label.height - 10))
        self.window_status_label.bind(size=lambda x, y: setattr(self.window_status_label.rect, 'size', (y[0], 10)))
        self.window_status_label.bind(pos=lambda x, y: setattr(self.window_status_label.rect, 'pos', (y[0], y[1])))
        self.layout.add_widget(self.window_status_label)

        self.sensor_data_layout = GridLayout(cols=2, spacing=1, padding=10, size_hint_y=1.5)
        with self.sensor_data_layout.canvas.before:
            Color(0, 0, 0, 1)  # Black color
            self.sensor_data_layout.rect = Rectangle(size=self.sensor_data_layout.size, pos=self.sensor_data_layout.pos)
        self.sensor_data_layout.bind(size=lambda x, y: setattr(self.sensor_data_layout.rect, 'size', y))
        self.sensor_data_layout.bind(pos=lambda x, y: setattr(self.sensor_data_layout.rect, 'pos', y))

        # Humidity Status
        inside_humidity_label = Label(text='Inside Humidity: ', bold=True, font_size=90)
        with inside_humidity_label.canvas.before:
            Color(0.5, 0.5, 0.5, 1)  # Grey color
            inside_humidity_label.rect = Rectangle(size=(inside_humidity_label.width, 2), pos=(inside_humidity_label.x, inside_humidity_label.y + inside_humidity_label.height))
        inside_humidity_label.bind(size=lambda x, y: setattr(inside_humidity_label.rect, 'size', (y[0], 2)))
        inside_humidity_label.bind(pos=lambda x, y: setattr(inside_humidity_label.rect, 'pos', (y[0], y[1])))
        self.sensor_data_layout.add_widget(inside_humidity_label)
        self.inside_humidity_value = Label(text='', font_size=90)
        with self.inside_humidity_value.canvas.before:
            Color(0.5, 0.5, 0.5, 1)  # Grey color
            self.inside_humidity_value.rect = Rectangle(size=(self.inside_humidity_value.width, 2), pos=(self.inside_humidity_value.x, self.inside_humidity_value.y + self.inside_humidity_value.height))
        self.inside_humidity_value.bind(size=lambda x, y: setattr(self.inside_humidity_value.rect, 'size', (y[0], 2)))
        self.inside_humidity_value.bind(pos=lambda x, y: setattr(self.inside_humidity_value.rect, 'pos', (y[0], y[1])))
        self.sensor_data_layout.add_widget(self.inside_humidity_value)

        outside_humidity_label = Label(text='Outside Humidity: ', bold=True, font_size=90)
        with outside_humidity_label.canvas.before:
            Color(0.5, 0.5, 0.5, 1)  # Grey color
            outside_humidity_label.rect = Rectangle(size=(outside_humidity_label.width, 2), pos=(outside_humidity_label.x, outside_humidity_label.y + outside_humidity_label.height))
        outside_humidity_label.bind(size=lambda x, y: setattr(outside_humidity_label.rect, 'size', (y[0], 2)))
        outside_humidity_label.bind(pos=lambda x, y: setattr(outside_humidity_label.rect, 'pos', (y[0], y[1])))
        self.sensor_data_layout.add_widget(outside_humidity_label)
        self.outside_humidity_value = Label(text='', font_size=90)
        with self.outside_humidity_value.canvas.before:
            Color(0.5, 0.5, 0.5, 1)  # Grey color
            self.outside_humidity_value.rect = Rectangle(size=(self.outside_humidity_value.width, 2), pos=(self.outside_humidity_value.x, self.outside_humidity_value.y + self.outside_humidity_value.height))
        self.outside_humidity_value.bind(size=lambda x, y: setattr(self.outside_humidity_value.rect, 'size', (y[0], 2)))
        self.outside_humidity_value.bind(pos=lambda x, y: setattr(self.outside_humidity_value.rect, 'pos', (y[0], y[1])))
        self.sensor_data_layout.add_widget(self.outside_humidity_value)

        # Temperature Status
        inside_temperature_label = Label(text='Inside Temperature: ', bold=True, font_size=90)
        with inside_temperature_label.canvas.before:
            Color(0.5, 0.5, 0.5, 1)  # Grey color
            inside_temperature_label.rect = Rectangle(size=(inside_temperature_label.width, 2), pos=(inside_temperature_label.x, inside_temperature_label.y + inside_temperature_label.height))
        inside_temperature_label.bind(size=lambda x, y: setattr(inside_temperature_label.rect, 'size', (y[0], 2)))
        inside_temperature_label.bind(pos=lambda x, y: setattr(inside_temperature_label.rect, 'pos', (y[0], y[1])))
        self.sensor_data_layout.add_widget(inside_temperature_label)
        self.inside_temperature_value = Label(text='', font_size=90)
        with self.inside_temperature_value.canvas.before:
            Color(0.5, 0.5, 0.5, 1)  # Grey color
            self.inside_temperature_value.rect = Rectangle(size=(self.inside_temperature_value.width, 2), pos=(self.inside_temperature_value.x, self.inside_temperature_value.y + self.inside_temperature_value.height))
        self.inside_temperature_value.bind(size=lambda x, y: setattr(self.inside_temperature_value.rect, 'size', (y[0], 2)))
        self.inside_temperature_value.bind(pos=lambda x, y: setattr(self.inside_temperature_value.rect, 'pos', (y[0], y[1])))
        self.sensor_data_layout.add_widget(self.inside_temperature_value)

        outside_temperature_label = Label(text='Outside Temperature: ', bold=True, font_size=90)
        with outside_temperature_label.canvas.before:
            Color(0.5, 0.5, 0.5, 1)  # Grey color
            outside_temperature_label.rect = Rectangle(size=(outside_temperature_label.width, 2), pos=(outside_temperature_label.x, outside_temperature_label.y + outside_temperature_label.height))
        outside_temperature_label.bind(size=lambda x, y: setattr(outside_temperature_label.rect, 'size', (y[0], 2)))
        outside_temperature_label.bind(pos=lambda x, y: setattr(outside_temperature_label.rect, 'pos', (y[0], y[1])))
        self.sensor_data_layout.add_widget(outside_temperature_label)
        self.outside_temperature_value = Label(text='', font_size=90)
        with self.outside_temperature_value.canvas.before:
            Color(0.5, 0.5, 0.5, 1)  # Grey color
            self.outside_temperature_value.rect = Rectangle(size=(self.outside_temperature_value.width, 2), pos=(self.outside_temperature_value.x, self.outside_temperature_value.y + self.outside_temperature_value.height))
        self.outside_temperature_value.bind(size=lambda x, y: setattr(self.outside_temperature_value.rect, 'size', (y[0], 2)))
        self.outside_temperature_value.bind(pos=lambda x, y: setattr(self.outside_temperature_value.rect, 'pos', (y[0], y[1])))
        self.sensor_data_layout.add_widget(self.outside_temperature_value)

        # Window Status
        window_status_label = Label(text='Window Status: ', bold=True, font_size=90)
        with window_status_label.canvas.before:
            Color(0.5, 0.5, 0.5, 1)  # Grey color
            window_status_label.rect = Rectangle(size=(window_status_label.width, 2), pos=(window_status_label.x, window_status_label.y + window_status_label.height))
        window_status_label.bind(size=lambda x, y: setattr(window_status_label.rect, 'size', (y[0], 2)))
        window_status_label.bind(pos=lambda x, y: setattr(window_status_label.rect, 'pos', (y[0], y[1])))
        self.sensor_data_layout.add_widget(window_status_label)
        self.window_status_value = Label(text='', font_size=90)
        with self.window_status_value.canvas.before:
            Color(0.5, 0.5, 0.5, 1)  # Grey color
            self.window_status_value.rect = Rectangle(size=(self.window_status_value.width, 2), pos=(self.window_status_value.x, self.window_status_value.y + self.window_status_value.height))
        self.window_status_value.bind(size=lambda x, y: setattr(self.window_status_value.rect, 'size', (y[0], 2)))
        self.window_status_value.bind(pos=lambda x, y: setattr(self.window_status_value.rect, 'pos', (y[0], y[1])))
        self.sensor_data_layout.add_widget(self.window_status_value)

        self.layout.add_widget(self.sensor_data_layout)

        # Back Button
        back_button = Button(text='Back', font_size=40, size_hint=(None, None), size=(100, 60))
        back_button.bind(on_press=self.backBtn)
        self.layout.add_widget(back_button)
        back_button.pos_hint = {'center_x': 0.5, 'y': 0}

        self.client = mqtt.Client()
        self.client.on_connect = self.on_connect
        self.client.on_message = self.on_message
        self.client.connect("broker.hivemq.com", 1883, 120)
        self.client.loop_start()
        self.client.subscribe("office/humidity_sensor")

        Clock.schedule_interval(self.update_labels, 4)
        
    def update_label_color(self, label):
        if label.text == 'OPEN':
            label.color = (0, 1, 0, 1)  # Green color
        elif label.text == 'CLOSED':
            label.color = (1, 0, 0, 1)  # Red color

    def on_connect(self, client, userdata, flags, rc):
        if rc == 0:
            client.connected_flag = True
            client.publish("office/connected/", 1, retain=True)
            client.subscribe("office/cmnd/#")
        else:
            client.bad_connection_flag = True

    def on_message(self, client, userdata, msg):
        if msg.topic == "office/humidity_sensor":
            data = json.loads(msg.payload.decode('utf-8'))
            self.inside_humidity_value.text = f' {data["inside_humidity"]} %'
            self.outside_humidity_value.text = f' {data["outside_humidity"]} %'
            self.inside_temperature_value.text = f' {data["inside_temp"]} \u00B0C'
            self.outside_temperature_value.text = f' {data["outside_temp"]} \u00B0C'
            if data["inside_humidity"] > data["outside_humidity"]:
                self.window_status_value.text = 'OPEN'
            else:
                self.window_status_value.text = 'CLOSED'
            self.update_label_color(self.window_status_value)

    def update_labels(self, dt):
        inside_humidity = round(random.uniform(0, 100), 2)
        outside_humidity = round(random.uniform(0, 100), 2)
        inside_temp = round(random.uniform(-10, 40), 2)
        outside_temp = round(random.uniform(-10, 40), 2)

        self.inside_humidity_value.text = f' {inside_humidity} %'
        self.outside_humidity_value.text = f' {outside_humidity} %'
        self.inside_temperature_value.text = f' {inside_temp} \u00B0C'
        self.outside_temperature_value.text = f' {outside_temp} \u00B0C'

        if inside_humidity > outside_humidity:
            self.window_status_value.text = 'OPEN'
        else:
            self.window_status_value.text = 'CLOSED'
        self.update_label_color(self.window_status_value)
  
    def schedule_update(self):
        Clock.schedule_once(self.update_callback, 5)

    def update_callback(self, dt):
        self.update_labels()

    def backBtn(self, instance):
        self.manager.current = 'main'    

class SmartOfficeBuildingSystemApp(App):
    def build(self):
        self.title = 'Smart Office Building System'
        self.screen_manager = ScreenManager()
        self.login_screen = LoginScreen(name='login')
        self.main_screen = MainScreen(name='main')
        self.temp_control_screen = TempControlScreen(name='temp_control')
        self.door_sensor_screen = DoorSensorScreen(name='door_sensor')
        self.light_sensor_screen = LightSensorScreen(name='light_sensor')
        self.window_sensor_screen = WindowSensorScreen(name='window_sensor')
        self.screen_manager.add_widget(self.login_screen)
        self.screen_manager.add_widget(self.main_screen)
        self.screen_manager.add_widget(self.temp_control_screen)
        self.screen_manager.add_widget(self.door_sensor_screen)
        self.screen_manager.add_widget(self.light_sensor_screen)
        self.screen_manager.add_widget(self.window_sensor_screen)
        return self.screen_manager

if __name__ == '__main__':
    SmartOfficeBuildingSystemApp().run()
