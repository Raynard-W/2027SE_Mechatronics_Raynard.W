"""from machine import Pin, PWM
from time import sleep
from servo import (
    Servo,
)  # If this import fails, use: from lib.servo import Servo

# Wiring confirmation:
# Left wheel servo signal  -> GP14
# Right wheel servo signal -> GP15

left = Servo(PWM(Pin(26)))
right = Servo(PWM(Pin(27)))

# Continuous-rotation servo convention:
# ~90 = stop, ~0 = full one way, ~180 = full the other way.
# Opposed mounting means opposite commands for straight motion.
LEFT_FWD = 0
LEFT_REV = 180
RIGHT_FWD = 180  # flip with RIGHT_REV if direction is wrong
RIGHT_REV = 0

try:
    # Ensure stopped first
    left.stop()
    right.stop()
    sleep(0.5)

    # Forward for 2 seconds
    left.set_angle(LEFT_FWD)
    right.set_angle(RIGHT_FWD)
    sleep(2)

    # Backward for 2 seconds
    left.set_angle(LEFT_REV)
    right.set_angle(RIGHT_REV)
    sleep(2)

    # Stop
    left.stop()
    right.stop()

    print("PASS")

finally:
    left.stop()
    right.stop()
    left.deinit()
    right.deinit()
"""

from machine import Pin, PWM
from time import sleep
from servo import Servo  # If needed: from lib.servo import Servo

# Servo signal pins (update if your wiring is different)
left = Servo(PWM(Pin(26)))
right = Servo(PWM(Pin(27)))

# Continuous-rotation servo values
STOP = 90
LEFT_FWD, LEFT_REV = 180, 0
RIGHT_FWD, RIGHT_REV = 0, 180  # swap these if direction is opposite

MOVE_TIME = 2  # seconds

try:
    # Stop first
    left.set_angle(STOP)
    right.set_angle(STOP)
    sleep(0.5)

    # Forward
    left.set_angle(LEFT_FWD)
    right.set_angle(RIGHT_FWD)
    sleep(MOVE_TIME)

    # Stop briefly
    left.set_angle(STOP)
    right.set_angle(STOP)
    sleep(0.5)

    # Reverse
    left.set_angle(LEFT_REV)
    right.set_angle(RIGHT_REV)
    sleep(MOVE_TIME)

    # Final stop
    left.set_angle(STOP)
    right.set_angle(STOP)
    print("PASS")

finally:
    left.set_angle(STOP)
    right.set_angle(STOP)
    left.deinit()
    right.deinit()
