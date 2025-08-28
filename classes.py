class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []


    def add_grade(self, grade):

        self.grades.append(grade)

    def get_average_grade(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)

    def __str__(self):
        return f"Name: {self.name}, Grades: {self.grades}, Average: {self.get_average_grade()}"
student1 = Student("Ana")
student1.add_grade(90)
student1.add_grade(85)
student1.add_grade(78)


print(student1)


class Classroom:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def get_top_students(self):
        return sorted(self.students, key=lambda s: s.get_average_grade(), reverse=True)[:3]

    def get_failed_students(self):
        failed_students = []
        for student in self.students:
            if student.get_average_grade() < 51:
                failed_students.append(student)
        return failed_students


classroom = Classroom()
classroom.add_student(student1)

student2 = Student("Salome")
student2.add_grade(87)
student2.add_grade(100)
student2.add_grade(45)
classroom.add_student(student2)

student3 = Student("Bob")
student3.add_grade(27)
student3.add_grade(60)
student3.add_grade(38)
classroom.add_student(student3)


print("Top students:")
for s in classroom.get_top_students():
    print(s)

print("\nFailed students:")
for s in classroom.get_failed_students():
    print(s)

