from course import Course
from student import Student
from itertools import combinations


class ExamScheduler:
    def __init__(self):
        self.courses = {}
        self.students = {}
        self.conflicts = set()
        self.timetable = {}

        self.available_slots = [
            "Monday Morning",
            "Monday Afternoon",
            "Tuesday Morning",
            "Tuesday Afternoon"
        ]

    def add_course(self, course_code):
        if course_code not in self.courses:
            self.courses[course_code] = Course(course_code)
            print(f"{course_code} added successfully.")
        else:
            print("Course already exists.")

    def register_student(self, name, course_list):
        student = Student(name)

        for course in course_list:
            if course not in self.courses:
                self.add_course(course)

            student.register_course(course)

        self.students[name] = student
        print(f"{name} registered successfully.")

    def detect_conflicts(self):
        self.conflicts.clear()

        for student in self.students.values():

            # Generate all pairs of courses
            for c1, c2 in combinations(student.courses, 2):

                # Store pair alphabetically
                pair = tuple(sorted((c1, c2)))
                self.conflicts.add(pair)

        print("Conflict detection complete.")

    def view_conflicts(self):
        if not self.conflicts:
            print("No conflicts found.")
            return

        print("\nCONFLICTS")
        print("-" * 30)

        for c1, c2 in sorted(self.conflicts):
            print(f"{c1} ↔️ {c2}")

    def generate_timetable(self):

        self.detect_conflicts()
        self.timetable.clear()

        course_slot = {}

        for course in self.courses:

            for slot in self.available_slots:

                conflict_found = False

                # Check courses already assigned to this slot
                for scheduled_course, scheduled_slot in course_slot.items():

                    if scheduled_slot == slot:

                        pair = tuple(sorted((course, scheduled_course)))

                        if pair in self.conflicts:
                            conflict_found = True
                            break

                if not conflict_found:
                    course_slot[course] = slot
                    break

        # Build timetable dictionary
        for course, slot in course_slot.items():

            if slot not in self.timetable:
                self.timetable[slot] = []

            self.timetable[slot].append(course)

        print("Timetable generated successfully.")

    def view_timetable(self):

        if not self.timetable:
            print("Generate timetable first.")
            return

        print("\nEXAM TIMETABLE")
        print("=" * 40)

        for slot in self.available_slots:

            print(f"\n{slot}")
            print("-" * 20)

            if slot in self.timetable:
                for course in self.timetable[slot]:
                    print(course)
            else:
                print("No exams")