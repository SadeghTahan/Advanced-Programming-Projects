class Human:
    counter = 0
    def __init__(self, name, age, height, weight):
        self.name = name
        self.age = age
        self.height = height
        self.weight = weight
        Human.counter += 1
    def die(self):
        Human.counter -= 1

class Course:
    def __init__(self, name, unit, grade, professor):
        self.name = name
        self.unit = unit
        self.grade = grade
        self.professor = professor

class Student(Human):
    def __init__(self, name, age, height, weight, student_id, major,):
        super().__init__(name, age, height, weight)
        self.student_id = student_id
        self.major = major
        self.courses = []
    def add_courses(self, course):
        self.courses.append(course)
    def calculate_gpa(self):
        total_grade = 0
        total_unit = 0
        for course in self.courses:
            total_grade += course.grade * course.unit
            total_unit += course.unit
        if total_unit == 0:
            return 0
        return total_grade / total_unit 
    def students_grades(self):
        for course in self.courses:
            print("Course name: " + course.name + "grade: " +
                   str(course.grade) + "professor: " + course.professor)
students = []
Q = input("Do you want to add student? (y/n):")
if Q == "y":
    while True:
        name = input("Enter student name: ")
        age = int(input("Enter student age: "))
        height = float(input("Enter student height: "))
        weight = float(input("Enter student weight: "))
        student_id = input("Enter student ID: ")
        major = input("Enter student major: ")

        student = Student(name, age, height, weight, student_id, major)
        students.append(student)

        while True:
            name = input("Enter course name: ")
            unit = int(input("Enter course unit: "))
            grade = float(input("Enter course grade: "))
            professor = input("Enter course professor: ")
            course = Course(name, unit, grade, professor)
            student.add_courses(course)
            Q = input("Add another course? (y/n): ")
            if Q == "n":
                break
        
        Q = input("Add another student? (y/n): ")
        if Q == "n":
            break
for student in students:
    print("Student: ", student.name)
    print("GPA: %.2f%%" %student.calculate_gpa())
    print("List of courses: ")
    student.students_grades()