from servo_drive import ServoDrive
from time import sleep

drive = ServoDrive()

try:
    drive.stop()
    sleep(0.5)

    drive.forward()
    sleep(2)

    drive.stop()
    print("PASS: forward drive test complete")

finally:
    drive.deinit()
