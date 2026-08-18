from py_scripts.display import StateDisplay
from py_scripts.sensors import SensorManager
from machine import Pin, PWM
from time import sleep
from servo import Servo


class RobotFacade:
    def __init__(self):
        self.sensor = SensorManager()
        self.display = StateDisplay()
        self.left = Servo(PWM(Pin(26)))
        self.right = Servo(PWM(Pin(27)))

        self.STOP = 90
        self.LEFT_FWD = 180
        self.RIGHT_FWD = 0

    def stop(self):
        self.left.set_angle(self.STOP)
        self.right.set_angle(self.STOP)
