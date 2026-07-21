class Student:
    def __init__(self,student_id,student_name,student_age,student_marks):
        self.student_id = student_id
        self.student_name = student_name
        self.student_age = student_age
        self.student_marks = student_marks

    def __str__(self):
        return f"{self.student_id} - {self.student_name} - {self.student_age} - {self.student_marks}\n"

class StudentManagement:
    def __init__(self):
        self.students = []
        self.load_students()

    def add_student(self,student):
        if self.search_student(student.student_id):
            print("Student Already Exists\n")
            return
        self.students.append(student)
        self.save_students()
        print("Student Added Successfully\n")

    def view_students(self):
        if not self.students:
            print("No Students Found\n")
        else:
            for student in self.students:
                print(student)

    def search_student(self,student_id):
        for student in self.students:
            if student.student_id == student_id:
                return student
        return None

    def update_student(self,student_id,new_name,new_age,new_marks):
        student=self.search_student(student_id)
        if not student:
            print("Student Not Found\n")
        else:
            student.student_name = new_name
            student.student_age = new_age
            student.student_marks = new_marks
            self.save_students()
            print("Student Updated Successfully\n")

    def delete_student(self,student_id):
        student=self.search_student(student_id)
        if not student:
            print("Student Not Found\n")
        else:
            self.students.remove(student)
            self.save_students()
            print("Student Deleted Successfully\n")

    def load_students(self):
        try:
            with open("students.txt","r") as file:
                for line in file:
                    student_id,student_name,student_age,student_marks = line.strip().split(",")
                    new_student = Student(int(student_id),student_name,int(student_age),int(student_marks))
                    self.students.append(new_student)
        except FileNotFoundError:
            pass

    def save_students(self):
        with open("students.txt","w") as file:
            for student in self.students:
                file.write(f"{student.student_id},{student.student_name},{student.student_age},{student.student_marks}\n")

student=StudentManagement()
print(
    "\n===== STUDENT MANAGEMENT SYSTEM ====="
    "\n1. Add Student"
    "\n2. View Students"
    "\n3. Search Student"
    "\n4. Update Student"
    "\n5. Delete Student"
    "\n6. Exit\n"
)
while True:
    try:
        choice = int(input("Enter your choice: "))
        if choice == 1:
            student_id=int(input("Enter Student ID: "))
            student_name=input("Enter Student Name: ")
            student_age=int(input("Enter Student Age: "))
            if student_age <= 0:
                print("Age must be greater than 0")
                continue
            student_marks=int(input("Enter Student Marks: "))
            if student_marks < 0 or student_marks > 100:
                print("Marks must be between 0 and 100")
                continue
            new_student=Student(student_id,student_name,student_age,student_marks)
            student.add_student(new_student)
        elif choice == 2:
            student.view_students()
        elif choice == 3:
            student_id=int(input("Enter Student ID: "))
            result=student.search_student(student_id)
            if result:
                print(result)
            else:
                print("Student Not Found\n")
        elif choice == 4:
            student_id=int(input("Enter Student ID: "))
            new_name=input("Enter New Student Name: ")
            new_age=int(input("Enter New Student Age: "))
            if new_age <= 0:
                print("Age must be greater than 0")
                continue
            new_marks=int(input("Enter New Student Marks: "))
            if new_marks < 0 or new_marks > 100:
                print("Marks must be between 0 and 100")
                continue
            student.update_student(student_id,new_name,new_age,new_marks)
        elif choice == 5:
            student_id=int(input("Enter Student ID: "))
            student.delete_student(student_id)
        elif choice == 6:
            print("Goodbye")
            break
        else:
            print("Invalid Choice")
    except ValueError:
        print("Please enter a valid number")
