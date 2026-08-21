from py_scripts.sensors import SensorManager
from machine import Pin, PWM
from time import sleep
from servo import Servo


sensor = SensorManager()
left = Servo(PWM(Pin(14)))
right = Servo(PWM(Pin(15)))

STOP = 0
RIGHT_FWD = 0
LEFT_FWD = 180


def stop():
    left.set_angle(STOP)
    right.set_angle(STOP)


def check_distance():
    distance = sensor.get_min_distance_mm()


    if distance is None:
        print("Distance reading failed")
        stop()
        return


    if distance < 200:
        print(f"Obstacle detected at {distance}mm!")
        stop()
        sleep(0.5)

        left.set_angle(0)
        right.set_angle(180)
        sleep(1.0)

        left.set_angle(LEFT_FWD)
        right.set_angle(RIGHT_FWD)
        sleep(2.0)

        left.set_angle(180)
        right.set_angle(0)
        sleep(1.0)

        stop()
        print("Obstacle cleared!")

    elif sensor.is_on_line():
        left.set_angle(LEFT_FWD)
        right.set_angle(RIGHT_FWD)

    else:
        stop()

    sleep(0.1)




# execution code
print("Robot starting")
while True:
    check_distance()
    sleep(0.1)