class Student:
    def __init__(self, student_id, name, age, course, marks):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.course = course
        self.marks = marks

    def display(self):
        return f"{self.student_id} | {self.name} | {self.age} | {self.course} | {self.marks}"