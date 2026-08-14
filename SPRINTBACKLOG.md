# Sprint Backlog

## Sprint 1 — Goal

To implement core functions of the Autonomous Differential Drive Maze-Navigation Mechatronic Prototype and ensure stable line following on a 2cm wide black track, efficient obstacle detection and avoidance, clear state communication through the OLED display to workers on the floor.

## Committed Items

| ID     | User Story                                                                                                                                                                                               | Priority   | Acceptance Criteria                                                                                                                                                                                                 | Status |
| ------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ |
| KB-001 | As a warehouse manager, I want the robot to track the 2cm wide black line to ensure it stays on the path safely                                                                                          | High       | (1)The three sensors, (left, right, middle) can contrast the black line with a light surface. (2)The middle of the robot stays directly below the 2cm black line while moving forward                               | To do  |
| KB-002 | As a floor worker, I want the robot to detect any obstacles / obstructions using its left and right ultrasonic rangefinders in order to avoid any collisions and interrupting with workflow on the floor | High       | (1) The ultrasonic rangefinders continuously scan and read elevated distances ahead of the chassis to detect any obstacles in its path (2) The rangefinders trigger a state when an obstacle is detected under 10cm | To do  |
| KB-003 | As a supervisor, I want the robot to continue driving forward however come to a stop if it loses the line to ensure it does not go off track if it momentarily loses the line                            | High       | (1) The robot drives forward for 1.5 seconds after losing the line. (2) System shuts down and robot comes to a stop.                                                                                                | To do  |
| KB-004 | As a supervisor, I want the robot to safely navigate its way around the warehouse environment and work its wya around detected obstacles and paths in its way to prevent manual intervention.            | High       | (1) Robot stops when obstacle is detected within its 10cm range, then does a 90 degree turn, and drives forward 25cm. (2) Robot does a counter 90 degree turn and returns to line tracking on its path.             | To do  |
| KB-005 | As a warehouse supervisor, I want the Robot to communicate the state of the vehicle at glance on the OLED display so I know what the Robot doing                                                         | High       | (1) Robot updates the text screen when performing a new action (2) Robot displays 1-2 word phrases based on its current state ("ROTATING, STATIONARY, MOVING, REVERSING, DETECTING, LINE SEARCHING")                | To do  |
| KB-006 | As a maintenance team worker, I want the obstacle distances or battery health on request so that I can evaluate faults of the robot without complex code                                                 | Medium/Low | (1) OLED display gives accurate readings of for battery health and rangefider distances                                                                                                                             | To do  |
| KB-007 | As a maintenance team worker, I want the prototype design so that any damaged sensors e.g line sensor, color sensors can be quickly replaced.                                                            | Medium     | (1) sensor and battery code are kept in separate files.                                                                                                                                                             | To do  |
| KB-008 | As the developer, I want exact code sources in the software to ensure that I know exactly which lines of code are causing errors.                                                                        | Medium     | (1) the computer gives exact lines of code for when the robot failed and what the robot was in the process of doing in the moment the robot was running.                                                            | To do  |

## Sprint Plan

- make the robot drive forward continuously
-

## Unit Test Summary Table

| Test ID | Test Name               | What It Tests  | Input                                                                                   | Expected Output                                                                                                                          | Actual Output                         | Pass / Fail |
| ------- | ----------------------- | -------------- | --------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------- | ----------- |
| T1-01   | Line tracking           | KB-001         | Place the robot on a 2cm wide black line (tape) track over a light surface (white)      | The robot continuously moves forward and is aligned over the black tape.                                                                 | The robot continuously drove forward. | Pass        |
| T1-02   | Line loss driving timer | KB-003         | Deliberately make a big white gap in the black line while the robot is driving forward. | The robot continues for 1.5 seconds when it loses the line, then stops and shits down.                                                   | d                                     | d           |
| T1-03   | Distance stop and turn  | KB-002, KB-004 | Place an object (solid object) 10cm in front of the robot while moving.                 | When it detects the obstacle in range, the robot stops, turns 90 degrees, moves 25cm forward, does a counter turn and continues forward. | d                                     | d           |
| T1-04   | OLED state update       | KB-005         | Seeing if the state changes when the robot is in a different action                     | The OLED clears the current message and updates it with the new message matching its current state                                       | d                                     | d           |

## Sprint Review

## Sprint Retrospective

## Unit Test Summary Table

| Test ID | Test Name              | What It Tests                                      | Input                                     | Expected Output                                       | Actual Output                           | Pass / Fail          |
| ------- | ---------------------- | -------------------------------------------------- | ----------------------------------------- | ----------------------------------------------------- | --------------------------------------- | -------------------- |
| T1-01   | Forward wheel movement | Both wheel servos drive the robot forward and stop | Run `sprint_1_wheels_test.py` on the Pico | Robot moves forward for the selected time, then stops | <!-- Write what physically happened --> | <!-- Pass / Fail --> |

## Sprint Review

<!-- Write after demonstrating Sprint 1. -->

## Sprint Retrospective

<!-- Write after reviewing Sprint 1. -->

---

## Sprint 2 — Goal

<!-- Write one small, demonstrable capability. -->

## Committed Items

<!-- Add only Product Backlog IDs selected for Sprint 2. -->

## Sprint Plan

<!-- Write your build and test steps. -->

## Unit Test Summary Table

| Test ID | Test Name | What It Tests | Input | Expected Output | Actual Output | Pass / Fail |
| ------- | --------- | ------------- | ----- | --------------- | ------------- | ----------- |
| T2-01   |           |               |       |                 |               |             |

## Sprint Review

<!-- Write after demonstrating Sprint 2. -->

## Sprint Retrospective

<!-- Write after reviewing Sprint 2. -->

---

## Sprint 3 — Goal

<!-- Write one small, demonstrable capability. -->

## Committed Items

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
