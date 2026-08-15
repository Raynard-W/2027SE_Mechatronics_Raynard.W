from PiicoDev_Ultrasonic import PiicoDev_Ultrasonic
from PiicoDev_VEML6040 import PiicoDev_VEML6040

range_left = PiicoDev_Ultrasonic(id=[0, 0, 0, 0])
range_right = PiicoDev_Ultrasonic(id=[1, 0, 0, 0])
colour_sensor = PiicoDev_VEML6040
# separate IDs for left and right sensors (V06)
