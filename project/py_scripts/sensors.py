from PiicoDev_Ultrasonic import PiicoDev_Ultrasonic
from PiicoDev_VEML6040 import PiicoDev_VEML6040

class SensorManager:
    """manages the inputs from left and right rangefinders and tracking sensor"""


    def __init__(self):
        self.range_left = PiicoDev_Ultrasonic(id=[0, 0, 0, 0])
        self.range_right = PiicoDev_Ultrasonic(id=[1, 0, 0, 0])
        self.colour_sensor = PiicoDev_VEML6040()


# separate IDs for left and right sensors (V06)


    def get_min_distance_mm(self):
        try:
            left_dist = (
                self.range_left.distance_mm
            )  # calls distance mm from left sensor and asks for its readings
            right_dist = (
                self.range_right.distance_mm
            )  # calls distance mm from right sensor and asks for its readings
            return min(
                left_dist, right_dist
            )  # returns closest distance from either left or right sensor
        except (
            Exception
        ):  # protection block try/except to catch errors before system crashes
            return 9999  # gives a fake max distance so the robot keeps driving.


    def is_on_line(self):
        try:
            data = (
                self.colour_sensor.read_data()
            )  # VEML6040 Colour sensor reads the light off the floor.
            return (
                data["al"] < 50
            )  # returns true if ambient data is below 50 (meaning is on black line)
        except Exception:
            return False
