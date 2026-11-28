
class Student:
    # Constructor
    def __init__(self, name, student_id, email, age, department):
        self.name = name
        self.student_id = student_id
        self.__email = email
        self.age = age
        self.department = department

    # Encapsulation - Getter Method
    def get_email(self):
        return self.__email

    # Display Student Information
    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Student ID: {self.student_id}")
        print(f"Email: {self.get_email()}")
        print(f"Age: {self.age}")
        print(f"Department: {self.department}")

    # Calculate Result using *args
    def calculate_result(self, *marks):
        if len(marks) == 0:
            return "No marks provided"

        total_marks = sum(marks)
        average_marks = total_marks / len(marks)

        if average_marks >= 80:
            grade = "A+"
        elif average_marks >= 70:
            grade = "A"
        elif average_marks >= 60:
            grade = "B"
        elif average_marks >= 50:
            grade = "C"
        elif average_marks >= 40:
            grade = "D"
        else:
            grade = "F"

        return average_marks, grade

    # Default Argument
    def get_details(self, include_email=True):
        print(f"Name: {self.name}")
        print(f"Department: {self.department}")

        if include_email:
            print(f"Email: {self.get_email()}")

    # **kwargs Method
    def update_details(self, **kwargs):
        for key, value in kwargs.items():
            if key == "name":
                self.name = value
            elif key == "age":
                self.age = value
            elif key == "department":
                self.department = value

    # Student Type Method
    def get_student_type(self):
        return "General Student"


# Undergraduate Student Class (Inheritance)
class UndergraduateStudent(Student):

    def __init__(self, name, student_id, email, age, department, semester):
        super().__init__(name, student_id, email, age, department)
        self.semester = semester

    # Method Overriding
    def display_info(self):
        super().display_info()
        print(f"Semester: {self.semester}")

    def get_student_type(self):
        return "Undergraduate Student"


# Graduate Student Class (Inheritance)
class GraduateStudent(Student):

    def __init__(self, name, student_id, email, age, department, research_topic):
        super().__init__(name, student_id, email, age, department)
        self.research_topic = research_topic

    # Method Overriding
    def display_info(self):
        super().display_info()
        print(f"Research Topic: {self.research_topic}")

    def get_student_type(self):
        return "Graduate Student"


# Creating Student Objects
student1 = Student("Anika", "101", "anika@example.com", 20, "CST")
student2 = Student("Miyad", "102", "miyad@example.com", 22, "EEE")

undergrad1 = UndergraduateStudent(
    "Anika", "103", "anika@example.com", 20, "CST", "5th"
)

grad1 = GraduateStudent(
    "Miyad", "104", "miyad@example.com", 24, "CST",
    "Artificial Intelligence"
)


# Display General Student Information
print("\n===== General Student 1 =====")
student1.display_info()
print("Result:", student1.calculate_result(85, 75, 90))
print("Student Type:", student1.get_student_type())

print("\n===== General Student 2 =====")
student2.display_info()
print("Result:", student2.calculate_result(60, 70, 80))
print("Student Type:", student2.get_student_type())


# Display Undergraduate Student Information
print("\n===== Undergraduate Student =====")
undergrad1.display_info()
print("Result:", undergrad1.calculate_result(85, 90, 80))
print("Student Type:", undergrad1.get_student_type())


# Display Graduate Student Information
print("\n===== Graduate Student =====")
grad1.display_info()
print("Result:", grad1.calculate_result(75, 80, 85))
print("Student Type:", grad1.get_student_type())


# Polymorphism
print("\n===== Polymorphism =====")

students = [student1, student2, undergrad1, grad1]

for student in students:
    print(student.get_student_type())


# Testing Default Arguments
print("\n===== Default Argument Testing =====")

student1.get_details()
student1.get_details(False)


# Testing **kwargs
print("\n===== Updating Student Information =====")

student1.update_details(age=21, department="CSE")

student1.display_info()


# Testing *args with Different Number of Marks
print("\n===== Testing *args =====")

print("Two Marks:", student1.calculate_result(80, 90))
print("Three Marks:", student1.calculate_result(85, 75, 90))
print("Four Marks:", student1.calculate_result(80, 85, 90, 95))
print("No Marks:", student1.calculate_result())
