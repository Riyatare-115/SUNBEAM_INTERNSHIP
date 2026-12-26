#Q15.Create a class Teacher with name.Create a class Course that is associated with a Teacher Display course and teacher details
class Teacher:
    def __init__(self, name):
        self.name = name

    def display_teacher(self):
        print("Teacher Name:", self.name)


class Course:
    def __init__(self, course_name, teacher):
        self.course_name = course_name
        self.teacher = teacher

    def display_course(self):
        print("Course Name:", self.course_name)
        self.teacher.display_teacher()



t1 = Teacher("Mr. Patil")


c1 = Course("Python Programming", t1)

c1.display_course()