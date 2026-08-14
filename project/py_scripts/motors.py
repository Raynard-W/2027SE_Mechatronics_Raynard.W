from machine import Pin, PWM
from time import sleep
from servo import Servo

left = Servo(PWM(Pin(26)))
right = Servo(PWM(Pin(27)))

STOP = 90
LEFT_FWD = 180
RIGHT_FWD = 0
MOVE_TIME = 0

try:
    left.set_angle(STOP)
    right.set_angle(STOP)
    sleep(0.5)
    #Tells the left and right servos to stop before going forward

    left.set_angle(LEFT_FWD)
    right.set_angle(RIGHT_FWD)
    # Motors turn on and forward because of the opposite angles of the left and right servo

    left.set_angle(STOP)
    right.set_angle(STOP)
    print("PASS: forward drive test complete")