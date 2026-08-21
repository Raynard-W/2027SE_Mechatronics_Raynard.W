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

-TempeHS MicroPython DevContainer template: https://github.com/TempeHS/TempeHS_MicroPython_DevContainer
PiicoDev sensor libraries 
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

The mechatronic/vehicle operates in an flat, indoor area with a a continuous 2cm black line, which simulates a warehouse environment.

### 2.5 Design & Implementation Philosophy (Wagile)

The project starts with a Waterfall approach regarding class diagrams and requirement definitions. Then it shifts to an Agile approach for its induvidual sprints with regular git commits.

---

## 3. System Context & Constraints

### 3.1 Constraints

| ID  | Constraint           | Rationale                                                                             |
| --- | -------------------- | ------------------------------------------------------------------------------------- |
| C-1 | 10-20 ms tick budget | Execution loops must process every tick to avoid time lags or bugs in the system.     |
| C-2 | Chassis dimensions   | The physical space of the structure is limited to 205mm in length and 115mm in width. |
| C-3 | Battery power                     | The robot must run on a battery power, which limits its runtime.                                                                                    |
| C-4 | One color sensor                    | Line detection uses one VEML6040 color sensor.                                                                                     |
| C-5 | I2C bus sharing                    | The PiicoDev sensors ultrasonic, color, OLED operate on the same i2c bus and must use unique addresses.                                                                                     |
| C-6 | Micropython on raspberry pi pico                    | All code must run within MicroPython's available library.                                                                                    |

### 3.2 Assumptions

-It is assumed that the line markings are continuous and the power battery remains sufficient enough to power the servos.
It is assumed that the battery is sufficiently charged to ensure it can withold the servos during testing and deployment.

- ***

## 4. Functional Requirements

### 4.1 Navigation & Movement

| ID   | Requirement                                                          | Priority | Verification                            |
| ---- | -------------------------------------------------------------------- | -------- | --------------------------------------- |
| FR-1 | System should continuously follow black line path                    | High     | Read colour sensors                     |
| FR-2 | System should decide wether an obstacle is ahead and within its range.           | High     | Check ultrasonic rangefinder. |
| FR-3 | Make sure froward driving is stable。 | High     | Manual observations with testing.           |
| FR-4 | Stop forward movement when obstacle is detected in range of 200mm             | High     | Testing brakes when obstacle in range   |
| FR-5 | The robot must pivot approximately left or right during obstacle avoidance.                       | High     | Testing wheels and turning              |
| FR-6 | Resume checking for line after avoiding obstacles.                             | Medium     | Observing robot behavior after obstacle is cleared.        |
| FR-7 | Stop movement when line can no longer be detected.                                   | High     | Removing the line under the sensor and confirm the robot stops.                  |

### 4.2 State Management & Control

| ID    | Requirement                                                                                                                       | Priority | Verification                                                    |
| ----- | --------------------------------------------------------------------------------------------------------------------------------- | -------- | --------------------------------------------------------------- |
| FR-8  | Robot must follow 2cm black line                                                                                                  | High     | Test with line sensors                                          |
| FR-9  | Stop when an obstacle is detected within 20cm, then pivot 90 degrees, drive forward 25cm, then pivot again and continue its path. | High     | Measure the stop, turn and go forward distance.                 |
| FR-10 | Maintain the states : Stationary, moving, rotating, reversing, detecting obstacle, obstacle detected, searching.             | High     | Make sure all states are implemented in code                    |
| FR-11 | When a gap in the path occurs, robot should be in searching state and continue until line is found                       | High     | Have a small gap in the line and test the robot moving over it. |

### 4.3 User Interface (Observer Feedback)

| ID    | Requirement                                                                                                                       | Priority | Verification                                                                                        |
| ----- | --------------------------------------------------------------------------------------------------------------------------------- | -------- | --------------------------------------------------------------------------------------------------- |
| FR-12 | The OLED display will continuously update its current state when in operation                                                     | High     | Observing the OLED display screen while it is performing its movements                              |
| FR-13 | Display its current obstacle distance and how far it is                                                                           | Low      | Not implemented in build.                                  |
| FR-14 | Display an error message on the OLED display when unable to update its current state for the maintenance team to assist with bugs | Low      | Not implemented in build.

---

## 5. Non-Functional (Performance) Requirements

| ID    | Category | Requirement (measurable) | Target |
| ----- | -------- | ------------------------ | ------ |
| NFR-1 |Responsiveness          | The time between the robot detecting an obstacle within its range and stopping.                         |0.5 seconds        |
| NFR-2 |Responsiveness          |Time between the OLED updating its state when a new action is being performed.                          |around 0.2 seconds.        |
| NFR-3 |Accuracy           |The obstacle stopping distance should allow the robot to stop safely without collisions.                          |Stops within its range of 20cm.        |
| NFR-4 |Reliability          | Sensor read failures should not crash the control loop                         |      Read failures return a fallback value instead of a bug/error.  |         
| NFR-5 |Maintainability          |                        The servos, sensors, display are controlled by their own class.  |  Confirmed with code review.      |
| NFR-6 |Testability          |            Each class can be unit tested independent of the full robot loop              |Ensure there is a test file for each class.        |
| NFR-7 |power health          |                 The robot should operate continuously for unit testing without running out of battery health.         |10 minutes of continuous unit tesing.        |
| NFR-8 |Documentation          |          Each git commit describes the change being made.                |Conventional git commits with correct formats.        |

---

## 6. User Interface Requirements

### 6.1 State Indicator Mapping

| State | Indicator | Meaning |
| ----- | --------- | ------- |
|Obstacle detected       |"Obstacle detected!"           |An object has been detected within the range of 200mm ahead.         |
|Rotating       |"Rotating"           |The robot is turning 90 degrees to clear the obstacle.         |
|Searching       |"Searching"           |The robot is searching for the line.         |
|Moving       |"Moving"           | The robot is driving forward        |
|Reversing (not implemented)       |(Not implemented)            | Robot is driving backwards (reversing)        |
|Stationary       |(not implemented)            | The robot is on but not moving.        |

### 6.2 UI Constraints
- The OLED is 128x64 pixels, so messages would be shown through 1-2 small phrases instead of detailed sentences. 
---

## 7. Hardware & Interface Requirements

### 7.1 Hardware Components (Summary)

| Component | Purpose | Qty | Interface (pin/protocol) |
| --------- | ------- | --- | ------------------------ |
|Raspberry pi pico           | Microcontroller         |1     |                          -|
|Custom power conditioner board           |Voltage regulation         |1     |-                         |
|LiPo 18650 battery           |Power Supply         |    2 |-                          |
|PiicoDev ultrasonic rangefinder (I²C)           |Distance sensing         |1-2     | I2C                         |
|PiicoDev SSD1306 OLED display (I²C)           | Supervisor Display        |1    |  I2C, 128x64 resolution                        |
|PiicoDev VEML6040 colour sensor (I²C)           |Surface/line colour         |1     |  I2C                        |
|Line-following sensors (digital and analog GPIO)           |Path detection         |optional     | -                         |
|Continuous rotation servo     |Left wheel drive       |1     |PWM, GPIO 14
|Continuous rotation servo wheel drive     |Right wheel drive       |1     |PWM, GPIO 15
### 7.2 Software / Hardware Interfaces

-All PiicoDev sensors communicate with the raspberry pico on a shared i2C bus.

-The OLED display is controlled by the PiicoDev_SSD1306 library, called by a custom StateDisplay class.

-Servos are run by PWM signals generated from Pico's GPIO pins.

### 7.3 Power Requirements (Summary)

| Parameter                    | Value                                                                 |
| ---------------------------- | --------------------------------------------------------------------- |
| Supply voltage               | 7.4 V nominal (6.0V - 8.4V)                |
| Estimated total current draw | 450–850 mA              |
| Battery capacity             | 2200 mAh                 |
| Estimated runtime            | ~1.8–3.4 h practical continuous movement |


## 8. Data & Object-Oriented Design Requirements

| ID    | Requirement | OOP Technique |
| ----- | ----------- | ------------- |
| OOP-1 |The robot's behavior is controlled through the RobotFacade class which combines the servo, sensor and display classes.             | Facade pattern / composition              |
| OOP-2 |Servo hardware details are hidden behind a set_angle() interface.             |Encapsulation.               |
| OOP-3 |Sensor reading is hidden behind SensorManager and only reveals get_min_distance_mm() and is_on_line()             |Encapsulation               |
| OOP-4 |Display code is in its own StateDisplay class.             |Encapsulation               |
| OOP-5 |Each class is testable and reachable through its own unit test file.             |Single Responsibility.               |

---

## 9. Acceptance Criteria & Test Mapping

| Requirement ID | Acceptance Criterion (Definition of Done) | Test Type | Evidence |
| -------------- | ----------------------------------------- | --------- | -------- |
|FR4, FR-9                |Robot stops within 200mm of a detected obstacle                                           |Unit test.           |Robot output (failed)          |
|FR-5, FR-9                | Robot turns away and back towards its original pathway.                                           |Hardware test           |Robot observation (failed)          |
|FR-8                |is_on_line() returns True if over the black line and False if not.                                           |Unit test           |Color test readings (failed)          |
|FR-10, FR-12                |OLED displays Obstacle detected!/Rotating/Moving/Searching at correct times.                                           |Unit test           |Test_state_display.py output (failed)          |
|NFR-4                |Sensor read failure does not crash control loop.                                           |Unit test           |Error test, show safe fallback instead of bug. (failed)          |


---

## 10. Assumptions, Dependencies & Risks

### 10.1 Dependencies

-The TempeHS DevContainer template and Pi Pico Bridge tool must function properly for code to upload and run correctly.
-PiicoDev sensor libraries are correcely installed and imported on the Pico (PiicoDev_Ultrasonic, PiicoDev_VEML6040, PiicoDev_SSD1306)
-A properly tested line_brightness_limit value taken from testing of the robot's color sensor and test surface is requires to ensure is_on_line() to work properly.

### 10.2 Risk Register

| ID  | Risk | Likelihood | Impact | Mitigation |
| --- | ---- | ---------- | ------ | ---------- |
| R-1 |The color sensor cannot detect wether the lines curve, causing the robot to lose the line on curves.      |High            |Medium        |Known as a limitation. Basic line following and detection would be sufficient.            |
| R-2 |The I2C addresses clash together with the two ultrasonic rangefinders if not set up properly.      |Medium            |High        |Ensuring proper address values in code before unit testing.            |
| R-3 |line_brightness_limit is light dependant and may need adjustments in other areas.      |Medium            |Medium        |The line_brightness_limit value is determined through testing in the specific environment to ensure no future errors with lighting.            |
| R-4 |Battery running out during unit testing may lead to sensor faults or errors.      |Low            |High        |Make sure battery is fully charged before testing.            |

---

## 11. Glossary

| Term | Definition |
| ---- | ---------- |
| I2C     |two wire communication protocol used to connect sensors, displays to the Pico            |
|PWM      |(Pulse - Width Modulation) - used to control servo speed.            |
|PiicoDev      |A range of I2C modules utilized for this project.            |
|WAgile      |A hybrid project management strategy combining Waterfall(Linear planning method) and Agile (iterative approach broken down into short cycles) to ensure productivity.            |
|Encapsulation      |Hidding internal complex code details behind a class method.            |
|Facade      |A single class that simplifies all other subsystems, in this case RobotFacade which drives servos, calibrates sensors and display.           |

---

## 12. Revision History

| Version | Date | Author | Changes |
| ------- | ---- | ------ | ------- |
|v1.O         |03/08/2026      |Raynard Widagdo        |Initial SRS draft made.         |
|v1.1         |9/08/2026      |Raynard Widagdo        |SRS completed up to 5.0         |
|v1.2         |20/08/2026      |Raynard Widagdo        |completed uo to 6.0         |
|v1.3         |210/08/2026      |Raynard Widagdo        |Filled in NFR, UI, Hardware, OOP, Test Mapping, Risks, Glossary based on code.         |
|v1.4         |21/08/2026      |Raynard Widagdo        |SRS complete.         |
---

> **Sign-off:**
Raynard Widagdo