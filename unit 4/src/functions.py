import csv
import os

BASE_FOLDER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_FILE = os.path.join(BASE_FOLDER, "data", "students.csv")
REPORT_FOLDER = os.path.join(BASE_FOLDER, "reports")
FIELDS = ["roll", "name", "department", "maths", "science", "english", "attendance"]


def ask_marks(subject):
    while True:
        try:
            marks = float(input("Enter " + subject + " marks (0-100): "))
            if 0 <= marks <= 100:
                return marks
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Please enter a number.")


def ask_attendance():
    while True:
        try:
            value = float(input("Enter attendance percentage (0-100): "))
            if 0 <= value <= 100:
                return value
            print("Attendance must be between 0 and 100.")
        except ValueError:
            print("Please enter a number.")


def ask_roll():
    while True:
        roll = input("Enter roll number: ").strip()
        if roll.isdigit():
            return roll
        print("Roll number must contain digits only.")


def calculate_average(student):
    marks = [student["maths"], student["science"], student["english"]]
    return sum(marks) / len(marks)


def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


def save_data(students):
    try:
        os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
        with open(DATA_FILE, "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()
            for student in students:
                writer.writerow(student)
        print("Data saved.")
    except OSError:
        print("Could not save the file.")


def load_data():
    students = []
    try:
        with open(DATA_FILE, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                row["maths"] = float(row["maths"])
                row["science"] = float(row["science"])
                row["english"] = float(row["english"])
                row["attendance"] = float(row["attendance"])
                students.append(row)
    except FileNotFoundError:
        print("No saved file found. Starting with empty records.")
    except (ValueError, KeyError):
        print("The data file has wrong values.")
    return students


def search_student(students, roll):
    for student in students:
        if student["roll"] == roll:
            return student
    return None


def add_student(students):
    roll = ask_roll()
    if search_student(students, roll) is not None:
        print("This roll number already exists.")
        return
    name = input("Enter name: ").strip().title()
    department = input("Enter department: ").strip().upper()
    student = {
        "roll": roll,
        "name": name,
        "department": department,
        "maths": ask_marks("Maths"),
        "science": ask_marks("Science"),
        "english": ask_marks("English"),
        "attendance": ask_attendance(),
    }
    students.append(student)
    save_data(students)
    print("Student added.")


def update_student(students):
    roll = ask_roll()
    student = search_student(students, roll)
    if student is None:
        print("Student not found.")
        return
    print("Leave a value blank to keep the old one.")
    name = input("New name (" + student["name"] + "): ").strip().title()
    if name != "":
        student["name"] = name
    for subject in ["maths", "science", "english"]:
        value = input("New " + subject + " marks (" + str(student[subject]) + "): ").strip()
        if value != "":
            try:
                value = float(value)
                if 0 <= value <= 100:
                    student[subject] = value
                else:
                    print("Invalid marks. Old value kept.")
            except ValueError:
                print("Invalid number. Old value kept.")
    save_data(students)
    print("Student updated.")


def delete_student(students, roll):
    student = search_student(students, roll)
    if student is None:
        print("Student not found.")
        return
    students.remove(student)
    save_data(students)
    print("Student deleted.")


def show_student(student):
    average = calculate_average(student)
    print("Roll:", student["roll"])
    print("Name:", student["name"])
    print("Department:", student["department"])
    print("Maths:", student["maths"], "Science:", student["science"], "English:", student["english"])
    print("Average:", round(average, 2), "Grade:", calculate_grade(average))
    print("Attendance:", student["attendance"], "%")


def generate_report(students):
    if len(students) == 0:
        print("No records to report.")
        return
    os.makedirs(REPORT_FOLDER, exist_ok=True)
    report_path = os.path.join(REPORT_FOLDER, "report_card.txt")
    averages = [calculate_average(s) for s in students]
    lines = []
    lines.append("STUDENT REPORT CARD")
    lines.append("=" * 60)
    for number, student in enumerate(students, start=1):
        average = calculate_average(student)
        lines.append(
            str(number) + ". " + student["roll"] + " " + student["name"]
            + " | Avg: " + str(round(average, 2))
            + " | Grade: " + calculate_grade(average)
            + " | Attendance: " + str(student["attendance"]) + "%"
        )
    lines.append("=" * 60)
    lines.append("Total students: " + str(len(students)))
    lines.append("Class average: " + str(round(sum(averages) / len(averages), 2)))
    lines.append("Highest average: " + str(round(max(averages), 2)))
    lines.append("Lowest average: " + str(round(min(averages), 2)))
    ranked = sorted(students, key=calculate_average, reverse=True)
    lines.append("Topper: " + ranked[0]["name"])
    try:
        with open(report_path, "w") as file:
            file.write("\n".join(lines))
    except OSError:
        print("Could not write the report.")
        return
    print("\n".join(lines))
    print("Report saved in", report_path)


def attendance_report(students):
    if len(students) == 0:
        print("No records.")
        return
    for student in students:
        status = "OK"
        if student["attendance"] < 75:
            status = "SHORTAGE"
        print(student["roll"], student["name"], student["attendance"], "%", status)
