import json
import os
from student import Student

class StudentManager:
    def __init__(self):
        self.students = []
        self.file_name = "students.json"
        self.load_data()

    def add_student(self, student: Student):
        self.students.append(student)

    def view_students(self):
        if not self.students:
            print("No students added yet.")
            return
        print("\n--- Students List ---")
        for s in self.students:
            print(s)

    def save_data(self):
        data = [{"name": s.name, "age": s.age, "grade": s.grade} for s in self.students]
        with open(self.file_name, "w") as f:
            json.dump(data, f)

    def load_data(self):
        if os.path.exists(self.file_name):
            with open(self.file_name, "r") as f:
                data = json.load(f)
                for s in data:
                    self.students.append(Student(s["name"], s["age"], s["grade"]))
