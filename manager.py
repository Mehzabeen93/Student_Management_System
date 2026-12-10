
import json
from student import Student


class StudentManager:

    def __init__(self, filename="students.json"):
        self.filename = filename
        self.students = []
        self.load_students()

    # Load students from JSON file
    def load_students(self):
        try:
            with open(self.filename, "r") as file:
                data = json.load(file)

                for item in data:
                    student = Student(
                        item["student_id"],
                        item["name"],
                        item["grade"]
                    )
                    self.students.append(student)

        except (FileNotFoundError, json.JSONDecodeError):
            self.students = []

    # Save students to JSON file
    def save_students(self):
        data = []

        for student in self.students:
            data.append({
                "student_id": student.student_id,
                "name": student.name,
                "grade": student.grade
            })

        with open(self.filename, "w") as file:
            json.dump(data, file, indent=4)

    # Add a student
    def add_student(self, student_id, name, grade):

        if not student_id.strip() or not name.strip() or not grade.strip():
            print("All fields are required!")
            return

        for student in self.students:
            if student.student_id == student_id:
                print("Student ID already exists!")
                return

        new_student = Student(student_id, name, grade)
        self.students.append(new_student)
        self.save_students()

        print("Student added successfully!")

    # Display all students
    def view_students(self):

        if not self.students:
            print("No student records found.")
            return

        print("\n" + "=" * 50)
        print(f"{'ID':<12} {'NAME':<20} {'GRADE':<10}")
        print("=" * 50)

        for student in self.students:
            student.display()

        print("=" * 50)

    # Search student
    def search_student(self, student_id):

        for student in self.students:
            if student.student_id == student_id:
                student.display()
                return

        print("Student not found!")

    # Update student
    def update_student(self, student_id):

        for student in self.students:
            if student.student_id == student_id:

                name = input("Enter new name: ")
                grade = input("Enter new grade: ")

                if not name.strip() or not grade.strip():
                    print("Name and grade cannot be empty!")
                    return

                student.name = name
                student.grade = grade

                self.save_students()
                print("Student updated successfully!")
                return

        print("Student not found!")

    # Delete student
    def delete_student(self, student_id):

        for student in self.students:
            if student.student_id == student_id:

                self.students.remove(student)
                self.save_students()

                print("Student deleted successfully!")
                return

        print("Student not found!")
