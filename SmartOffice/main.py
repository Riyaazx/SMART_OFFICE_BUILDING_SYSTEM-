import subprocess

pythontype = 'python3'


# create subprocesses to run multiple files at once
file_1 = subprocess.Popen([pythontype, 'temp_control.py']) # subprocess for temp_control.py
file_2 = subprocess.Popen([pythontype, 'Door_sensor.py'])     # subprocess for Door_sensor.py
file_3 = subprocess.Popen([pythontype, 'Light_sensor.py'])     # subprocess for Light_sensor.py
file_4 = subprocess.Popen([pythontype, 'window_sensor.py'])     # subprocess for window_sensor.py

# close all subprocesses on exit
file_1.wait()
file_2.wait()
file_3.wait()
file_4.wait()