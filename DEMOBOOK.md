## DEMOBOOK

## How to run
- Confirm the pico is flashed with v1.0 - demo tagged commit
- Config.py pin numbers match the demo rig.
- Place robot at the start of the black line.
- Turn the robot on only from the battery pack.
- Confirm OLED turns on and displays initial state.

## Expected behaviour
- Robot drives forward continuously over the black line.
- Robot OLED displays "moving" while moving.
- If an obstacle is detected within 20cm, the robot will halt, displaying "Obstacle detected!", then turns 90 degrees and drives forward to clear the obstacle, turns back 90 degrees and drives forward
- If the line is lost while searching for the line,the robot stops and displays "searching".

## If something goes wrong
- Robot does not move when battery is started : check the battery connection and ensure battery is full health.
- OLED does not update states : Continue with demo, (meaning OLED aspect failed).
- Robot loses the line and cannot drive forward continuously : Commit this error (the aspect is known as a limitation of the robot).