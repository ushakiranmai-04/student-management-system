from student import Student
from student_manager import StudentManager

def menu():
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")

def main():
    manager = StudentManager()

    while True:
        menu()
        choice = input("Enter your choice: ")
        if choice == "1":
            name = input("Enter student name: ")
            age = int(input("Enter age: "))
            grade = input("Enter grade: ")
            student = Student(name, age, grade)
            manager.add_student(student)
            print("Student added successfully!")
        elif choice == "2":
            manager.view_students()
        elif choice == "3":
            manager.save_data()
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()
