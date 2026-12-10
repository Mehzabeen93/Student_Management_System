
from manager import StudentManager

manager = StudentManager()

while True:

    print("\n================================")
    print("     STUDENT MANAGEMENT SYSTEM")
    print("================================")

    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        student_id = input("Enter Student ID: ")
        name = input("Enter Student Name: ")
        grade = input("Enter Student Grade: ")

        manager.add_student(student_id, name, grade)

    elif choice == "2":
        manager.view_students()

    elif choice == "3":
        student_id = input("Enter Student ID to search: ")
        manager.search_student(student_id)

    elif choice == "4":
        student_id = input("Enter Student ID to update: ")
        manager.update_student(student_id)

    elif choice == "5":
        student_id = input("Enter Student ID to delete: ")
        manager.delete_student(student_id)

    elif choice == "6":
        print("Exiting Student Management System...")
        break

    else:
        print("Invalid choice! Please try again.")
