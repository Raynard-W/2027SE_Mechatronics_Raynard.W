from py_scripts.sensors import SensorManager
from machine import Pin, PWM
from time import sleep
from servo import Servo

sensor = SensorManager()

left = Servo(PWM(Pin(26)))
right = Servo(PWM(Pin(27)))

STOP = 90
LEFT_FWD = 180
RIGHT_FWD = 0


def stop():
    left.set_angle(STOP)
    right.set_angle(STOP)


while True:
    distance = sensor.get_min_distance_mm()

    if distance < 200:
        print(f"Obstacle detected at {distance}mm!")
        stop()
        sleep(0.5)