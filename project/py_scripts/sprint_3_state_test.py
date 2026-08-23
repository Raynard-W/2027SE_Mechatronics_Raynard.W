from py_scripts.display import StateDisplay
from sensors import SensorManager
from machine import Pin, PWM
from time import sleep
from servo import Servo
from config import LEFT_SERVO_PIN, RIGHT_SERVO_PIN, OBSTACLE_DISTANCE_MM

class RobotFacade:
    def __init__(self):
        self.sensor = SensorManager()
        self.display = StateDisplay()
        self.left = Servo(PWM(Pin(LEFT_SERVO_PIN)))
        self.right = Servo(PWM(Pin(RIGHT_SERVO_PIN)))

        self.STOP = 90
        self.LEFT_FWD = 180
        self.RIGHT_FWD = 0

    def stop(self):
        self.left.set_angle(self.STOP)
        self.right.set_angle(self.STOP)

    def check_distance(self):
        distance = self.sensor.get_min_distance_mm()

        if distance is None:
            self.display.show("No Distance")
            print("Distance reading failed")
            self.stop()
            sleep(0.1)
            return

        if distance < 200:
            self.display.show("Obstacle!")
            print(f"Obstacle detected at {distance}mm!")
            self.stop()
            sleep(0.5)

            self.display.show("Rotating")
            self.left.set_angle(0)
            self.right.set_angle(180)
            sleep(1.0)

            self.left.set_angle(self.LEFT_FWD)
            self.right.set_angle(self.RIGHT_FWD)
            sleep(2.0)

            self.display.show("Rotating")
            self.left.set_angle(180)
            self.right.set_angle(0)
            sleep(1.0)

            self.stop()
            print("Obstacle cleared!")

        elif self.sensor.is_on_line():
            self.display.show("Moving!")
            self.left.set_angle(self.LEFT_FWD)
            self.right.set_angle(self.RIGHT_FWD)

        else:
            self.display.show("Searching")
            self.stop()

        sleep(0.1)


robot = RobotFacade()
print("Sprint 3 test start")
while True:
    robot.check_distance()
