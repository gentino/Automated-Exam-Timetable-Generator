from scheduler import ExamScheduler

scheduler = ExamScheduler()
def add_course_screen():
    course = input("Enter course code: ").upper()
    scheduler.add_course(course)


def register_student_screen():
    print()

    name = input("Student name: ")

    print("Enter courses separated by commas")
    courses = input("Courses: ").upper().split(",")

    course_list = []

    for course in courses:
        course_list.append(course.strip())

    scheduler.register_student(name, course_list)


def menu():

    while True:

        print("\nAUTOMATED EXAM TIMETABLE GENERATOR")
        print("=" * 40)
        print("1. Add Course")
        print("2. Register Student")
        print("3. Detect Conflicts")
        print("4. Generate Timetable")
        print("5. View Timetable")
        print("6. View Conflicts")
        print("7. Exit")

        choice = input("\nEnter choice: ")

        match choice:

            case "1":
                add_course_screen()

            case "2":
                register_student_screen()

            case "3":
                scheduler.detect_conflicts()
                scheduler.view_conflicts()

            case "4":
                scheduler.generate_timetable()

            case "5":
                scheduler.view_timetable()

            case "6":
                scheduler.view_conflicts()

            case "7":
                print("Goodbye!")
                break

            case _:
                print("Invalid choice.")


if __name__ == "__main__":
    menu()