# Student Record System (Version 3) - Documentation

## 1. Problem Understanding
Build a modular program that adds, searches, updates and deletes students, calculates marks, saves data permanently in a file and handles errors without crashing.

Modules: add student, search student, update student, delete student, calculate average, calculate grade, generate report, save data, load data.

## 2. Algorithms

### Student Registration
1. Ask roll number
2. If roll already exists, stop
3. Ask name, department, marks, attendance
4. Add record to list
5. Save list to file

### Record Searching
1. Take roll number
2. Check every record
3. If roll matches, return the record
4. If no record matches, return None

### Marks Calculation
1. Take maths, science, english marks
2. Add them
3. Divide by 3

### Grade Generation
1. Take average
2. 90 and above is A+, 80 A, 70 B, 60 C, 50 D, below 50 F

### Attendance Calculation
1. Take attendance percentage
2. If below 75, mark as SHORTAGE

### Report Generation
1. Calculate average and grade for every student
2. Find class average, highest, lowest and topper
3. Print and save in reports/report_card.txt

## 3. Flowcharts

### Student Registration
```mermaid
flowchart TD
    A([Start]) --> B[Enter roll number]
    B --> C{Digits only?}
    C -- No --> B
    C -- Yes --> D{Roll exists?}
    D -- Yes --> E[Show message] --> Z([End])
    D -- No --> F[Enter name, department, marks, attendance]
    F --> G{Marks 0 to 100?}
    G -- No --> F
    G -- Yes --> H[Add to list]
    H --> I[Save data] --> Z
```

### Student Search
```mermaid
flowchart TD
    A([Start]) --> B[Enter roll]
    B --> C[Loop through records]
    C --> D{Match found?}
    D -- Yes --> E[Show student] --> Z([End])
    D -- No --> F[Show not found] --> Z
```

### Update Record
```mermaid
flowchart TD
    A([Start]) --> B[Enter roll]
    B --> C{Found?}
    C -- No --> D[Show not found] --> Z([End])
    C -- Yes --> E[Enter new values or blank]
    E --> F{Valid?}
    F -- No --> G[Keep old value]
    F -- Yes --> H[Change value]
    G --> I[Save data]
    H --> I --> Z
```

### Delete Record
```mermaid
flowchart TD
    A([Start]) --> B[Enter roll]
    B --> C{Found?}
    C -- No --> D[Show not found] --> Z([End])
    C -- Yes --> E[Remove from list]
    E --> F[Save data] --> Z
```

### Save Data
```mermaid
flowchart TD
    A([Start]) --> B[Open students.csv for writing]
    B --> C{Opened?}
    C -- No --> D[Show error] --> Z([End])
    C -- Yes --> E[Write header]
    E --> F[Write each student]
    F --> G[Close file] --> Z
```

### Load Data
```mermaid
flowchart TD
    A([Start]) --> B[Open students.csv]
    B --> C{File found?}
    C -- No --> D[Start with empty list] --> Z([End])
    C -- Yes --> E[Read each row]
    E --> F[Convert marks to numbers]
    F --> G[Return list] --> Z
```

### Generate Report Card
```mermaid
flowchart TD
    A([Start]) --> B{Any records?}
    B -- No --> C[Show no records] --> Z([End])
    B -- Yes --> D[Find average and grade of each student]
    D --> E[Find class average, max, min, topper]
    E --> F[Print report]
    F --> G[Save report file] --> Z
```

## 4. Pseudocode

### add_student
```
INPUT roll
IF roll exists THEN PRINT message AND STOP
INPUT name, department
INPUT maths, science, english, attendance (repeat until 0 to 100)
APPEND student to list
CALL save_data
```

### search_student
```
FOR each student in list
    IF student roll equals roll THEN RETURN student
RETURN None
```

### update_student
```
INPUT roll
student = search_student(roll)
IF student is None THEN PRINT not found AND STOP
FOR each field
    INPUT new value
    IF value not blank AND valid THEN change field
CALL save_data
```

### delete_student
```
student = search_student(roll)
IF student is None THEN PRINT not found AND STOP
REMOVE student from list
CALL save_data
```

### calculate_grade
```
IF average >= 90 RETURN A+
ELSE IF average >= 80 RETURN A
ELSE IF average >= 70 RETURN B
ELSE IF average >= 60 RETURN C
ELSE IF average >= 50 RETURN D
ELSE RETURN F
```

### save_data and load_data
```
save_data: OPEN file for writing, WRITE header, WRITE every student, CLOSE
load_data: TRY OPEN file, READ rows, CONVERT numbers, RETURN list
           IF file missing RETURN empty list
```

## 5. Function Documentation
| Function | Purpose | Returns |
|---|---|---|
| ask_marks(subject) | Asks marks until valid | float |
| ask_attendance() | Asks attendance until valid | float |
| ask_roll() | Asks roll until digits only | string |
| calculate_average(student) | Average of 3 subjects | float |
| calculate_grade(average) | Grade letter | string |
| save_data(students) | Writes students.csv | None |
| load_data() | Reads students.csv | list |
| search_student(students, roll) | Finds a student | dict or None |
| add_student(students) | Adds a student | None |
| update_student(students) | Edits a student | None |
| delete_student(students, roll) | Removes a student | None |
| show_student(student) | Prints one student | None |
| generate_report(students) | Prints and saves report | None |
| attendance_report(students) | Lists attendance status | None |

Built-in functions used: sum, max, min, len, sorted, enumerate, range, float, round.

## 6. Exception Handling Report
| Situation | Handling |
|---|---|
| Marks not a number | ValueError caught, asks again |
| Marks outside 0 to 100 | Message shown, asks again |
| Roll number has letters | Asks again |
| Student not found | Message shown, menu continues |
| students.csv missing | Starts with empty records |
| students.csv has wrong values | Message shown, empty records |
| File cannot be written | OSError caught, message shown |
| Wrong menu choice | Message shown, menu again |

## 7. Test Cases
| No | Type | Input | Expected | Result |
|---|---|---|---|---|
| 1 | Unit | average of 88, 92, 79 | 86.33 | Pass |
| 2 | Unit | grade of 86.33 | A | Pass |
| 3 | Module | search roll 101 | Aarav Sharma shown | Pass |
| 4 | Module | search roll 999 | Not found | Pass |
| 5 | File | add student, restart | Student still present | Pass |
| 6 | File | delete students.csv | Starts empty, no crash | Pass |
| 7 | Exception | marks abc | Asks again | Pass |
| 8 | Boundary | marks 0 and 100 | Accepted | Pass |
| 9 | Boundary | marks -1 and 101 | Rejected | Pass |
| 10 | Exception | menu choice 9 | Invalid message | Pass |
| 11 | Integration | add, update, report | Report shows new data | Pass |

## 8. Screenshots
Save screenshots of the running program in the `screenshots` folder.
