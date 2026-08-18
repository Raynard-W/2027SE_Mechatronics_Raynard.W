from machine import Pin, PWM
from time import sleep
from servo import Servo


class ServoDrive:
    STOP = 90

    def __init__(self, left_pin=26, right_pin=27):
        self.left = Servo(PWM(Pin(left_pin)))
        self.right = Servo(PWM(Pin(right_pin)))

    def stop(self):
        self.left.set_angle(self.STOP)
        self.right.set_angle(self.STOP)

    def forward(self):
        self.left.set_angle(180)
        self.right.set_angle(0)

    def reverse(self):
        self.left.set_angle(0)
        self.right.set_angle(180)

    def deinit(self):
        self.stop()
        self.left.deinit()
        self.right.deinit()
