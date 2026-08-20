from machine import Pin, PWM
from time import sleep
from servo import Servo

# Fixed wheel-servo signal pins
left = Servo(PWM(Pin(14)))
right = Servo(PWM(Pin(15)))

# Continuous-rotation servo values.
# The wheels face opposite directions, so forward values are opposite.
STOP = 90
LEFT_FWD = 180
RIGHT_FWD = 0

MOVE_TIME = 2  # seconds

try:
    # Stop before movement
    left.set_angle(STOP)
    right.set_angle(STOP)
    sleep(0.5)

    # Drive forward
    left.set_angle(LEFT_FWD)
    right.set_angle(RIGHT_FWD)
    sleep(MOVE_TIME)

    # Stop safely
    left.set_angle(STOP)
    right.set_angle(STOP)
    print("PASS: forward drive test complete")

finally:
    left.set_angle(STOP)
    right.set_angle(STOP)
    left.deinit()
    right.deinit()
