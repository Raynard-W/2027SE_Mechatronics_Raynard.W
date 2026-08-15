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

Connect both line sensors and ultrasonic rangefinders,
implement the 1.5 line loss safety feature, and code
obstacle avoidance

<!-- Write one small, demonstrable capability. -->

## Committed Items

| ID     | User Story                                                                                                                   | Priority    | Acceptance Criteria                                                                                                                                         | Status      |
| ------ | ---------------------------------------------------------------------------------------------------------------------------- | ----------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------- |
| KB-001 | As a warehouse manager, I want the robot to track the 2cm black line and ensure it stays on the path safely                  | High        | (1) The 3 sensors contrast the black line with a light surface (white)                                                                                      | Not Started |
| KB-002 | As a floor worker, I want the robot to detect any obstacles in its pathway, with its left and right ultrasonic rangefinders. | High        | (1) The robot's ultrasonic rangefinders continuously scan distances ahead of its chassis. (2) The robot stops instantly if it detects anything within 20cm. | Not Started |
| KB-007 | As a maintenance worker, I want the files of code neatly organized in order to fix bugs easily.                              | High/Medium | (1) putting the motor code, sensor code, and the maneuver code in clear separate files.                                                                     | Not Started |

<!-- Add only Product Backlog IDs selected for Sprint 2. -->

## Sprint Plan

- Run basic code to verify that both i2c line sensors run properly
- Implement an if statement. If an object is detected within 20cm, trigger an automatic stop and a 25cm detour pivot.
- Implement a ticks.ms feature to measure time intervals. If the robot loses the line and stops detecting black, make the robot go forward for 1500 milliseconds before safely stopping.
- Running physical tests to ensure implemented features correctly work.<!-- Write your build and test steps. -->

## Unit Test Summary Table

| Test ID | Test Name                  | What It Tests                            | Input                                                             | Expected Output                                                                  | Actual Output       | Pass / Fail |
| ------- | -------------------------- | ---------------------------------------- | ----------------------------------------------------------------- | -------------------------------------------------------------------------------- | ------------------- | ----------- |
| T2-01   | 20cm obstacle detection    | If the robot stops for an obstacle.      | Place any object 15cm in front of the robot while it is driving.  | The servos and wheels stop, triggering it to implement it's 25cm maneuver pivot. | Waiting for testing | Not done    |
| T2-02   | 1.5 second safety net stop | If the off track safety net timer works. | Move the currently moving robot and place it off the black track. | The wheels spin for 1.5 seconds, then turns off safely.                          | not tested          | not done    |

## Sprint Review

<!-- Write after demonstrating Sprint 2. -->

## Sprint Retrospective

<!-- Write after reviewing Sprint 2. -->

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

<!-- Write after demonstrating Sprint 3. -->

## Sprint Retrospective

<!-- Write after reviewing Sprint 3. -->
<!-- ...existing Sprint 3 content... -->
