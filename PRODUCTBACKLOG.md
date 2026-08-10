# Product Backlog

## Vision

To build an Autonomous Differential Drive Maze-Navigation Mechatronic Prototype which can safely navigate an indoor warehouse environment while following a 2cm black line using it's line sensors, evade and work through obstacles with its left and right ultrasonic rangefinders and relay it's current state on an OLED screen.

<!-- Write one paragraph in your own words:
What problem your robot solves, who it helps, and what "finished" looks like. -->

## Backlog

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

## Changelog

- 2026-08-10 - Created the PRODUCTBACKLOG scaffold and added requirements
- 2026-08-10 — Added KB-001, KB-002, KB-003, KB-004, KB-005, KB-006, KB-007, KB-008
- 2026-08-10 - Updated the side go forward distance from 15 to 25cm as i realized 15cm was too short of a distance for robot to move forward in order to safely clear the obstacle.
