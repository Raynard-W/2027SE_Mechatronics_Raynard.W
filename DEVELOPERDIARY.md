# Developer Diary

> Entries are ordered with the newest entry at the top.



## Date
3 August 2026


## What I worked on

- Set up: added product backlog and sprintbacklog files. 

## What went wrong

- Nothing

## What I decided and why

- Started with PRODUCT backlog committed items and sprintbacklog uses these committed items from the file.

## Next step

- Start sprint 1 and get servos to drive.

## Date
3 August 2026


## What I worked on

- Added sanity test code for wheels.

## What went wrong

- Haven't tested code.

## What I decided and why

- committed the untested code so there was something to commit.

## Next step

- Actually test the sanity code to see if the wheels work.

## Date
4 August 2026


## What I worked on

- Ran sanity test code for OLED rangefinders and color sensors.

## What went wrong

- Nothing, code ran fine.

## What I decided and why

- Ensured sanity test code actually worked so i established any issues with the wiring first.

## Next step

- Work on SRS documentation.

## Date
9 August 2026


## What I worked on

- Worked on the SRS documentation (completed up to 5.0)

## What went wrong

- A lot of the "test fail/pass" couldn't be documented as i actually hadn't tested those parts and i chose to document early.

## What I decided and why

- I decided to just document it now and then fill it in later.

## Next step

- Continue filling other parts of the SRS.

## Date



## What I worked on

- Added 8 rows to the Product Backlog, each with an ID, user story, priority, and measurable acceptance criteria.

## What went wrong

- Nothing

## What I decided and why

- Deciided to fill the fail/pass after code implementation and testing was done.

## Next step

- Start on the wheel sanity check.


## Date
14 August 2026


## What I worked on

- Finished the sanity test code for the wheels
- Wheels worked - robot successfully drove forward.

## What went wrong

-Nothing.

## What I decided and why

- Made sure drive forward feature was stable, so sprint 1 had a solid test file to build sprint 2 on.

## Next step

- Start sprint 2: Obstacle detection with rangefinders.

## Date
18 August 2026


## What I worked on

- Simplified sprint 2 code
- Added a safeguard so if the distance sensor reading fails, the program will print ("distance reading failed") instead of crashing.
- Completed the SRS: finished sections up to 8, then added the final part covering hardware components and pin/protocol interfaces (section 7.1)
-  

## What went wrong

- Distance reading could have returned None on the reading leading the control loop to crash.

## What I decided and why

- Added a safe fallback method to ensure a failed sensor reading prints a clear message instead of letting it crash.
- Prioritise getting most documentation done.

## Next step
- Start sprint 3 code for state display and overall RobotFacade class


## Date
21 August 2026


## What I worked on


- add StateDisplay for OLED
- added imports for sprint 3 state tesing
- initialized robot motors, wheel values and stop logic
- added some logic from sprint_2_test but added state displays for different actions
- SRS completed fully.


## What went wrong

- Nothing (coding was fine).

## What I decided and why
- Again prioritise documentation as I had previously left a large amount of documentation to do later on.

## Next step
- Finish all documentation.


## Date
23 August 2026


## What I worked on


- Chose parallel as my installation method. Keep sprint 1 as a fallback and attempt sprint 2 and 3 build.  
- Tagged main branch as v1.0-demo
- Made by DEMOBOOK.md and documented startup guides, expected behaviour of the robot and errors if something goes wrong.


## What went wrong

- The sprint 2 and 3 code has not been implemented so it might pose a risk on implementation day. 

## What I decided and why
- Continue with the parallel method as having the sprint 1 fallback ensures something runs and does not completely fail.

## Next step
- Start on the 2 page report. 