class Student:
    def __init__(self, student_id, name, age, grade):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.grade = grade

    def display_info(self):
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Grade:", self.grade)


class StudentManagementSystem:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)
        return True

    def display(self):
        for student in self.students:
            student.display_info()

    def find(self, student_id):
        print("student id is", student_id)
        for student in self.students:
            if student.student_id == student_id:
                student.display_info()


def main():
    system = StudentManagementSystem()

    system.add_student(Student(1, "to", 20, "A"))
    system.add_student(Student(2, "to", 21, "B"))
    #system.display()
    system.find(1)

if __name__ == "__main__":
    main()
