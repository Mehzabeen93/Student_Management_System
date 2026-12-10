
class Student:

    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade

    def display(self):
        print(f"{self.student_id:<12} {self.name:<20} {self.grade}")
