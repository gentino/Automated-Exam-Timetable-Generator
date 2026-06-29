class Student:
    def __init__(self, name):
        self.name = name
        self.courses = []

    def register_course(self, course_code):
        if course_code not in self.courses:
            self.courses.append(course_code)

    def __str__(self):
        return self.name