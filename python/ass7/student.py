#Q5.Create a class Student with name and marks.Add a method to display student details


class student:
    def __init__(self, Name: str, marks: int):
        self.name = Name
        self.marks = marks

    def display_details(self):
        print(f"name: {self.name}")
        print(f"marks: {self.marks}")

p1 = student("rita", 50)
p1.display_details()