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
            return None

    def is_on_line(self):
        try:
            data = self.colour_sensor.readRGB()

            brightness = data["red"] + data["green"] + data["blue"]
            print("RGB:", data, "Brightness:", brightness)

            # Replace this with a limit chosen from your own black/floor tests.
            line_brightness_limit = YOUR_TESTED_LIMIT
            return brightness < line_brightness_limit

        except Exception:
            return None
