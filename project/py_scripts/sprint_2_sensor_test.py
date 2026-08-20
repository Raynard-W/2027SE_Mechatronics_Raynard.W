from py_scripts.sensors import SensorManager
from machine import Pin, PWM
from time import sleep
from servo import Servo

class RobotFacade:
    def __init__(self):
        self.sensor = SensorManager()
        self.left = Servo(PWM(Pin(14)))
        self.right = Servo(PWM(Pin(15)))

        self.STOP = 90
        self.LEFT_FWD = 180
        self.RIGHT_FWD = 0

    def stop(self):
        self.left.set_angle(self.STOP)
        self.right.set_angle(self.STOP)


    def check_distance(self):
        distance = self.sensor.get_min_distance_mm()


        if distance is None:
            print("Distance reading failed")
            self.stop()
            return


        if distance < 200:
            print(f"Obstacle detected at {distance}mm!")
            self.stop()
            sleep(0.5)

            self.left.set_angle(0)
            self.right.set_angle(180)
            sleep(1.0)

            self.left.set_angle(self.LEFT_FWD)
            self.right.set_angle(self.RIGHT_FWD)
            sleep(2.0)

            self.left.set_angle(180)
            self.right.set_angle(0)
            sleep(1.0)

            self.stop()
            print("Obstacle cleared!")

        elif self.sensor.is_on_line():
            self.left.set_angle(self.LEFT_FWD)
            self.right.set_angle(self.RIGHT_FWD)

        else:
            self.stop()

        sleep(0.1)




# execution code
robot = RobotFacade()
print("Robot starting")
while True:
    robot.check_distance()
    sleep(0.1)