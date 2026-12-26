#Q16.Create a class Student with name.Create a class Classroom that stores a list of students.Add a method to display all student names
class Student:
    def __init__(self, name):
        self.name = name


class Classroom:
    def __init__(self, students):
        self.students = students

    def display_students(self):
        print("Student Names:")
        for student in self.students:
            print(student.name)


s1 = Student("Riya")
s2 = Student("Priya")
s3 = Student("Sneha")


c1 = Classroom([s1, s2, s3])


c1.display_students()