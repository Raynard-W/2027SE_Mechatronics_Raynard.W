# Product Backlog

## Vision

To build an Autonomous Differential Drive Maze-Navigation Mechatronic Prototype which can safely navigate an indoor warehouse environment while following a 2cm black line using it's line sensors, evade and work through obstacles with its left and right ultrasonic rangefinders and relay it's current state on an OLED screen.

<!-- Write one paragraph in your own words:
What problem your robot solves, who it helps, and what "finished" looks like. -->

## Backlog

| ID     | User Story                                                                                                                                                                          | Priority | Acceptance Criteria                                                                                                                                      | Status                 |
| ------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------- |
| KB-004 | As a supervisor, I want the robot to safely navigate and maneuver around a warehouse environment and work its way around detected obstacles efficiently.                            | High     | (1)The robot can execute continuous forward movement forward                                                                                             | Done(Sprint 1)         |
| KB-001 | As a warehouse manager, I want the robot to track the 2cm black line and ensure it stays on the path safely                                                                         | High     | (1) The 3 sensors contrast the black line with a light surface (white)                                                                                   | To do (sprint 2)       |
| KB-002 | As a floor worker, I want the robot to detect any obstacles in its pathway, with its left and right ultrasonic rangefinders.                                                        | High     | (1) The robot's ultrasonic rangefinders continuously scan distances ahead of its chassis.                                                                | Not delivered (failed) |
| KB-003 | As a supervisor, I want the robot to continuously drive forward. However, in the case of the robot losing the 2cm black line, it comes to a stop to ensure it doesn't go off track. | High     | (1) The robot drives for 1.5 seconds after losing the line                                                                                               | Not delivered (failed) |
| KB-007 | As a maintenance team worker, I want the base prototype design so I quickly fix any parts of the design that are damaged.                                                           | Medium   | (1)Prototype and actual motor code are kept in seperate files to avoid confusion.                                                                        | Not delivered          |
| KB-005 | As a warehouse supervisor, I want the robot to communicate its current state of the vehicle so I know what it's doing.                                                              | High     | (1) Robot updates it OLED display screen whenever it changes actions.                                                                                    | Not delivered (failed) |
| KB-006 | As a maintenance team worker, I want the obstacle distances or battery health so I can evaluate faults without complex code.                                                        | Low      | (1) OLED gives the battery health percentage and obstacle distances on request.                                                                          | Not delivered          |
| KB-008 | As the developer, I want exact code sources in the software to ensure that I know exactly which lines of code are causing errors.                                                   | Medium   | (1) the computer gives exact lines of code for when the robot failed and what the robot was in the process of doing in the moment the robot was running. | Not delivered          |

## Changelog

- 2026-08-10 - Created the PRODUCTBACKLOG scaffold and added requirements
- 2026-08-10 — Added KB-001, KB-002, KB-003, KB-004, KB-005, KB-006, KB-007, KB-008
- 2026-08-10 - Updated the side go forward distance from 15 to 25cm as i realized 15cm was too short of a distance for robot to move forward in order to safely clear the obstacle.
- Had to change most of the items as I had to make the process very simple.
