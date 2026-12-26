#Q18.Create a class Employee with name and salary.Create a class Company that stores multiple employees.Add a method to display all employee details


class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print(f"Employee Name: {self.name}")
        print(f"Salary: {self.salary}")


class Company:
    def __init__(self):
        self.employees = []

    def add_employee(self, emp):
        self.employees.append(emp)

    def display_all(self):
        for emp in self.employees:
            emp.display()


e1 = Employee("Riya", 25000)
e2 = Employee("Priya", 30000)

c = Company()

c.add_employee(e1)
c.add_employee(e2)

c.display_all()