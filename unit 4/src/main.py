import functions


def show_menu():
    print()
    print("===== STUDENT RECORD SYSTEM =====")
    print("1. Add student")
    print("2. Search student")
    print("3. Update student")
    print("4. Delete student")
    print("5. Show all students")
    print("6. Generate report card")
    print("7. Attendance report")
    print("8. Exit")


def main():
    students = functions.load_data()
    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            functions.add_student(students)
        elif choice == "2":
            student = functions.search_student(students, functions.ask_roll())
            if student is None:
                print("Student not found.")
            else:
                functions.show_student(student)
        elif choice == "3":
            functions.update_student(students)
        elif choice == "4":
            functions.delete_student(students, functions.ask_roll())
        elif choice == "5":
            if len(students) == 0:
                print("No records.")
            for student in students:
                functions.show_student(student)
                print("-" * 30)
        elif choice == "6":
            functions.generate_report(students)
        elif choice == "7":
            functions.attendance_report(students)
        elif choice == "8":
            functions.save_data(students)
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 8.")


main()
