# Anmerkungen

## basecar.py

Contains class BaseCar, which can be used as an alternative to the own development from project phase 1. The class Basecar is based on serveral class described in basisklassen.py.

## basisklassen.py

Contains several classes used in BaseCar (also see projectphase 1).

## basisklassen_cam.py

Contains a class Camera.

## SimpleRemoteControl.py

A simple remote control for BaseCar. It makes use of sys.stdin to steer the car. The car is controlled by the keyboard. A wifi connection is not required. Furthermore, it allows to record images as JPG while driving and includes the steering as well as the speed as a part of the name of the JPG-file.

## DashRemoteControl.py

A remote control realized as a web-application using a WiFi-connection. An Dash-app is running on the RPi as a server. It allows to control the car by the frontend of the application using a brower of any other computer, which can reach the app. 

The car is controlled by the keyboard. 

The app allows to record images as JPG while driving and includes the steering as well as the speed as a part of the name of the JPG-file.

Additional Python pakeges required:
- pip3 install dash-extension=0.0.71

## DashmobileRemoteControl

A remote control realized as a web-application using a WiFi-connection. An Dash-app is running on the RPi as a server. It allows to control the car by the frontend of the application using a brower of any other computer, which can reach the app. 

The car is controlled by serveral buttons on the screen. The key controller is a joystick. 

The app allows to record images as JPG while driving and includes the steering as well as the speed as a part of the name of the JPG-file.

Additional Python pakeges required:
- pip3 install dash==2.4.1
- pip3 install dash-renderjson
- pip3 install dash-daq
