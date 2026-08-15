# Software Requirements Specification (SRS)

## Autonomous Differential Drive Maze-Navigation Mechatronic Prototype

| Field                | Detail                                                              |
| -------------------- | ------------------------------------------------------------------- |
| **Project Title**    | Autonomous Differential Drive Maze-Navigation Mechatronic Prototype |
| **Student Name(s)**  | Raynard Widagdo                                                     |
| **Class / Course**   | Year 11 Software Engineering                                        |
| **Repository**       | 2027SE_Mechatronics_Raynard.W                                       |
| **Template Source**  | TempeHS MicroPython DevContainer Template                           |
| **Document Version** | v1.0                                                                |
| **Date**             | 03/8/2026                                                           |
| **Status**           | Planning and requirements                                           |

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Overall Description](#2-overall-description)
3. [System Context & Constraints](#3-system-context--constraints)
4. [Functional Requirements](#4-functional-requirements)
5. [Non-Functional (Performance) Requirements](#5-non-functional-performance-requirements)
6. [User Interface Requirements](#6-user-interface-requirements)
7. [Hardware & Interface Requirements](#7-hardware--interface-requirements)
8. [Data & Object-Oriented Design Requirements](#8-data--object-oriented-design-requirements)
9. [Acceptance Criteria & Test Mapping](#9-acceptance-criteria--test-mapping)
10. [Assumptions, Dependencies & Risks](#10-assumptions-dependencies--risks)
11. [Glossary](#11-glossary)
12. [Revision History](#12-revision-history)

---

## 1. Introduction

### 1.1 Purpose

To establish the functional specifications for an object oriented mechatronic prototype. This file serves as a reference for design and testing values of the prototype.

### 1.2 Scope

**In scope:**

- -Path tracking of continuous marks, ultrasonic obstacle sensor detection, 90 degree turns, OLED status delivery on request.
- **Out of scope:**

-Remote control over robot,path finding and rerouting.

### 1.3 Definitions & Acronyms

See [Glossary](#11-glossary).

### 1.4 References

-
-
- ***

## 2. Overall Description

### 2.1 Product Perspective

This prototype is a control based mechatronic running on a microcontroller. It reads nearby obstacles, and commands wheels to reroute to another path. It acts as a transportational asset in a warehouse industry environment.

### 2.2 Product Functions (Summary)

- -Detects obstacles with ultrasonic range finder, triggering stop state.
  -Reads left and right sensors to determine which way to proceed.
  -Displays current robot state on an OLED display.

### 2.3 User Characteristics

| User / Stakeholder   | Description                                                                        | Needs                                                                                        |
| -------------------- | ---------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| Warehouse supervisor | On the floor, monitoring and working with the prototype.                           | Requires immediate state of the robot on request to investigate errors without complex code. |
| Maintenance team     | Detects and works through errors with the mechatronic, e.g broken wheels, battery. | Requires layout of the mechatronic to replace i2c batteries.                                 |
| Software developer   | Codes and determines how the prototype will run.                                   | Regular run-time code to check for any code errors to check performance.                     |

### 2.4 Operating Environment

The mechatronic/vehicle operates in an flat, indoor warehouse.

### 2.5 Design & Implementation Philosophy (Wagile)

The project starts with a Waterfall approach regarding class diagrams and requirement definitions. Then it shifts to an Agile approach for its induvidual sprints with regular git commits.

---

## 3. System Context & Constraints

### 3.1 Constraints

| ID  | Constraint           | Rationale                                                                             |
| --- | -------------------- | ------------------------------------------------------------------------------------- |
| C-1 | 10-20 ms tick budget | Execution loops must process every tick to avoid time lags or bugs in the system.     |
| C-2 | Chassis dimensions   | The physical space of the structure is limited to 205mm in length and 115mm in width. |
| C-3 | d                    | d                                                                                     |
| C-4 | d                    | d                                                                                     |
| C-5 | d                    | d                                                                                     |
| C-6 | d                    | d                                                                                     |

### 3.2 Assumptions

-It is assumed that the line markings are continuous and the power battery remains sufficient enough to power the servos.

- ***

## 4. Functional Requirements

### 4.1 Navigation & Movement

| ID   | Requirement                                                          | Priority | Verification                            |
| ---- | -------------------------------------------------------------------- | -------- | --------------------------------------- |
| FR-1 | System should continuously follow black line path                    | High     | Read colour sensors                     |
| FR-2 | System should decide which path is clear of an obstacle              | High     | Check both left and right range sensors |
| FR-3 | Make sure froward driving is stable using the ultrasonic range finer | High     | Testing distance calculations           |
| FR-4 | Stop forward movement when obstacle is detected in range             | High     | Testing brakes when obstacle in range   |
| FR-5 | The robot must pivot 90-degrees left or right.                       | High     | Testing wheels and turning              |
| FR-6 | Continue on line path after rerouting                                | High     | Recovery path path finding tests        |
| FR-7 | Stop systems when goal is reached                                    | High     | System complete tests                   |

### 4.2 State Management & Control

| ID    | Requirement                                                                                                                       | Priority | Verification                                                    |
| ----- | --------------------------------------------------------------------------------------------------------------------------------- | -------- | --------------------------------------------------------------- |
| FR-8  | Robot must follow 2cm black line                                                                                                  | High     | Test with line sensors                                          |
| FR-9  | Stop when an obstacle is detected within 20cm, then pivot 90 degrees, drive forward 25cm, then pivot again and continue its path. | High     | Measure the stop, turn and go forward distance.                 |
| FR-10 | Maintain the states : Stationary, moving, rotating, reversing, detecting obstacle, obstacle detected, line searching.             | High     | Make sure all states are implemented in code                    |
| FR-11 | When a gap in the path occurs, robot should be in searching for line state and continue until line is found                       | High     | Have a small gap in the line and test the robot moving over it. |

### 4.3 User Interface (Observer Feedback)

| ID    | Requirement                                                                                                                       | Priority | Verification                                                                                        |
| ----- | --------------------------------------------------------------------------------------------------------------------------------- | -------- | --------------------------------------------------------------------------------------------------- |
| FR-12 | The OLED display will continuously update its current state when in operation                                                     | High     | Observing the OLED display screen while it is performing its movements                              |
| FR-13 | Display its current obstacle distance and how far it is                                                                           | Low      | Place objects in its sensors range and verify the distance changed                                  |
| FR-14 | Display an error message on the OLED display when unable to update its current state for the maintenance team to assist with bugs | Low      | When a path failure occurs test and implement an error message when unable to update current status |

---

## 5. Non-Functional (Performance) Requirements

| ID    | Category | Requirement (measurable) | Target |
| ----- | -------- | ------------------------ | ------ |
| NFR-1 |          |                          |        |
| NFR-2 |          |                          |        |
| NFR-3 |          |                          |        |
| NFR-4 |          |                          |        |
| NFR-5 |          |                          |        |
| NFR-6 |          |                          |        |
| NFR-7 |          |                          |        |
| NFR-8 |          |                          |        |

---

## 6. User Interface Requirements

### 6.1 State Indicator Mapping

| State | Indicator | Meaning |
| ----- | --------- | ------- |
|       |           |         |
|       |           |         |
|       |           |         |
|       |           |         |
|       |           |         |
|       |           |         |

### 6.2 UI Constraints

---

## 7. Hardware & Interface Requirements

### 7.1 Hardware Components (Summary)

| Component | Purpose | Qty | Interface (pin/protocol) |
| --------- | ------- | --- | ------------------------ |
|           |         |     |                          |
|           |         |     |                          |
|           |         |     |                          |
|           |         |     |                          |
|           |         |     |                          |
|           |         |     |                          |
|           |         |     |                          |
|           |         |     |                          |

### 7.2 Software / Hardware Interfaces

-
-
-

### 7.3 Power Requirements (Summary)

| Parameter                    | Value |
| ---------------------------- | ----- |
| Supply voltage               |       |
| Estimated total current draw |       |
| Battery capacity             |       |
| Estimated runtime            |       |

---

## 8. Data & Object-Oriented Design Requirements

| ID    | Requirement | OOP Technique |
| ----- | ----------- | ------------- |
| OOP-1 |             |               |
| OOP-2 |             |               |
| OOP-3 |             |               |
| OOP-4 |             |               |
| OOP-5 |             |               |

---

## 9. Acceptance Criteria & Test Mapping

| Requirement ID | Acceptance Criterion (Definition of Done) | Test Type | Evidence |
| -------------- | ----------------------------------------- | --------- | -------- |
|                |                                           |           |          |
|                |                                           |           |          |
|                |                                           |           |          |
|                |                                           |           |          |
|                |                                           |           |          |
|                |                                           |           |          |

---

## 10. Assumptions, Dependencies & Risks

### 10.1 Dependencies

-
-
-

### 10.2 Risk Register

| ID  | Risk | Likelihood | Impact | Mitigation |
| --- | ---- | ---------- | ------ | ---------- |
| R-1 |      |            |        |            |
| R-2 |      |            |        |            |
| R-3 |      |            |        |            |
| R-4 |      |            |        |            |

---

## 11. Glossary

| Term | Definition |
| ---- | ---------- |
|      |            |
|      |            |
|      |            |
|      |            |
|      |            |
|      |            |

---

## 12. Revision History

| Version | Date | Author | Changes |
| ------- | ---- | ------ | ------- |
|         |      |        |         |
|         |      |        |         |

---

> **Sign-off:**
