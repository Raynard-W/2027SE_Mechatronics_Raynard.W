# Sprint Backlog

## Sprint 1 — Goal

To implement code for the motors to work and acheive continuous forward movement.

## Committed Items

| ID     | User Story                                                                                                                                                              | Priority | Acceptance Criteria                             | Status |
| ------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- | ----------------------------------------------- | ------ |
| KB-004 | As a supervisor, I want the robot to efficiently and safely navigate throughout the warehouse environment and work its way around paths to prevent manual intervention. | High     | (1) robot executes continuous forward movement. | Done   |

## Sprint Plan

- Write basic baseline code for opposite wheel values (180 and 0) for the robot to drive forward

## Unit Test Summary Table

| Test ID | Test Name              | What It Tests                                      | Input                                     | Expected Output                                       | Actual Output                                                             | Pass / Fail |
| ------- | ---------------------- | -------------------------------------------------- | ----------------------------------------- | ----------------------------------------------------- | ------------------------------------------------------------------------- | ----------- |
| T1-01   | Forward wheel movement | Both wheel servos drive the robot forward and stop | Run `sprint_1_wheels_test.py` on the Pico | Robot moves forward for the selected time, then stops | The robot drove forward continuously for the selected time, then stopped. | Pass        |

## Sprint Review

## Which committed items were delivered? Which weren't, and why?

The committed item delivered was KB-004. The robot successfully utilized its motors and executed continuous forward movement. No items were left undelivered as the code and specifications of the robot had to be stripped down to make it simple.

## What did the Unit Test Summary Table reveal? (Refer to specific Test IDs.)

Unit test T1-01 revealed that the rotation motors successfully responded to the PWM pins. This propelled the robot forward for exactly 2 seconds and shut down after without any errors.

## What changes did this sprint produce in the Product Backlog (new items, re-prioritisations, removals)? List each change with its reason.

- I moved KB-007 to sprint 2
- It was easier to manage the separate code files in sprint 2 as sprint 1 was fully focused on getting the motors to drive forward. <!-- Write after demonstrating Sprint 1. -->

## Sprint Retrospective

## What about your process worked well this sprint?

Limiting the process of sprint 1 to just the wheels worked exceptionally well. It allowed me to make the process simple and not overcomplicated it by not doing multiple things at once. I also implemented a try/finally code process as it ensured that all the code inside this block ran and prevented any crashing.

## What about your process worked badly?

I intitially planned to make it go forward, rotate and overcome the obstacle all at once, overcomplicating things, causing my SPRINTBACKOG.md to be overcrowded and messy with everything trying to work at once.

## What will you do differently in Sprint 2?

I will use strict git commits with correct labels. After each unit test, I will commit. Every 10 or so lines of code, I will ensure each component of code works instead of trying to run the whole block of code at once.

<!-- Write after reviewing Sprint 1. -->

---

## Sprint 2 — Goal

With the conclusion of sprint 2, the robot will track paths on a black line. It should continuously follow the 2cm black path to track the maze, use its ultrasonic rangefinders to detect obstacles within a 20cm range, and execute 90 degree pivot maneuvers to dodge obstacles before returning to path finding.

<!-- Write one small, demonstrable capability. -->

## Committed Items

| ID     | User Story                                                                                                                   | Priority    | Acceptance Criteria                                                                                                                                         | Status      |
| ------ | ---------------------------------------------------------------------------------------------------------------------------- | ----------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------- |
| KB-001 | As a warehouse manager, I want the robot to track the 2cm black line and ensure it stays on the path safely                  | High        | (1) The 3 sensors contrast the black line with a light surface (white)                                                                                      | Not delivered |
| KB-002 | As a floor worker, I want the robot to detect any obstacles in its pathway, with its left and right ultrasonic rangefinders. | High        | (1) The robot's ultrasonic rangefinders continuously scan distances ahead of its chassis. (2) The robot stops instantly if it detects anything within 20cm. | Not delivered |
| KB-007 | As a maintenance worker, I want the files of code neatly organized in order to fix bugs easily.                              | High/Medium | (1) putting the motor code, sensor code, and the maneuver code in clear separate files.                                                                     | Not delivered |

<!-- Add only Product Backlog IDs selected for Sprint 2. -->

## Sprint Plan

- Run basic code to verify that both i2c line sensors run properly
- Code forward commands and opposite wheel commands to pivot and dodge obstacles.
- Running physical tests to ensure implemented features correctly work.<!-- Write your build and test steps. -->

## Unit Test Summary Table
| Test ID | Test Name | What It Tests | Input | Expected Output | Actual Output | Pass / Fail |
| ------- | --------- | ------------- | ----- | ---------------- | -------------- | ----------- |
| T2-01   |Line navigation           |If the robot can safely follow the 2cm black line.               |Place the robot on a section of the black line.       |is_on_line() returns True. Both servos turn on and start driving.                  | Did not execute. Startup error: 'ImportError: no module named 'sensors'.               |             Fail|
| T2-02   |Obstacle detection           | If the robot can efficiently detect obstacles within its 200mm range.              |Place an obstacle within 15cm of the robot.       | Distance < 200 triggers, causing the stop function to run and the robot stops immediately                  |  Did not execute, startup import error              |   Fail          |
| T2-03   |90 Obstacle maneuver           | If the robot can do 90 degree pivots away from the obstacle and execute maneuvers.              |Triggered checking obstacles and lets the robot do its obstacle avoidance.       |Turns left, then drives forward for 2 seconds (25 cm) and spins back right.                  |Did not execute. Startup import error.                |   Fail          |

## Sprint Review

## Which committed items were delivered? Which weren't, and why?
- KB-001 (Tracking Lines), KB-002 (Obstacle Avoidance), KB-005 (1.5 second lines loss timer) all were not delivered,code gave import and startup errors when trying to run the code for Tracking lines and obstacle avoidance on the RobotFacade class. 1.5 second line loss was wiped from the process and not implemented at all due to trying to simplify the project process.
## What did the Unit Test Summary Table reveal? (Refer to specific Test IDs.)
T2-01, T2-02, T2-03 all failed due to ImportErrors. (from py_scripts.sensors import SensorManager) could not be resolved. This revealed that better structural code review would have caught the bugs and resolved them. 
## What changes did this sprint produce in the Product Backlog (new items, re-prioritisations, removals)? List each change with its reason.
<!-- Write after demonstrating Sprint 2. -->
- KB-003, the 1.5 second line loss timer which was originally planned was not implemented. Due to testing and being unable to run the line sensor code and tests, this feature could not be implemented.
## Sprint Retrospective

## What about your process worked well this sprint?
Splitting each hardware component into a separate class and pairing it with a test file that matched its name made it easy to locate where the files were.
## What about your process worked badly?
- The class methods were written with repeating import and attribute errors, causing the code to not run.
## What will you do differently in Sprint 3?
<!-- Write after reviewing Sprint 2. -->
- Try to ensure these errors do not occur again, carefully check code. I will keep the class file and test file structure.
---

## Sprint 3 — Goal

<!-- Write one small, demonstrable capability. -->

## Committed Items

| ID    | User Story              | Priority        | Acceptance Criteria | Status      |
| ----- | ----------------------- | --------------- | ------------------- | ----------- |
| PB-01 | [Write your user story] | High/Medium/Low | [Testable criteria] | Not Started |
| PB-02 | [Write your user story] | High/Medium/Low | [Testable criteria] | Not Started |
| PB-03 | [Write your user story] | High/Medium/Low | [Testable criteria] | Not Started |

<!-- Add only Product Backlog IDs selected for Sprint 3. -->

## Sprint Plan

<!-- Write your build and test steps. -->

## Unit Test Summary Table

| Test ID | Test Name | What It Tests | Input | Expected Output | Actual Output | Pass / Fail |
| ------- | --------- | ------------- | ----- | --------------- | ------------- | ----------- |
| T3-01   |           |               |       |                 |               |             |


## Sprint Review

## Which committed items were delivered? Which weren't, and why?

## What did the Unit Test Summary Table reveal? (Refer to specific Test IDs.)

## What changes did this sprint produce in the Product Backlog (new items, re-prioritisations, removals)? List each change with its reason.
<!-- Write after demonstrating Sprint 2. -->

## Sprint Retrospective

## What about your process worked well this sprint?

## What about your process worked badly?


<!-- Write after reviewing Sprint 3. -->
<!-- ...existing Sprint 3 content... -->
