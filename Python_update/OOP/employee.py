class Employee:
    def __init__(self, id, name, position, salary):
        self.id = id
        self.name = name
        self.position = position
        self.salary = salary

    def __str__(self):
        return f"ID: {self.id}, Name: {self.name}, Position: {self.position}, Salary: {self.net_salary()}"

    def calc_tax(self):
        return (self.salary - 5000) * 0.2 if self.salary > 5000 else 0  # Assuming a flat 20% tax rate

    def net_salary(self):
        return self.salary - self.calc_tax()


employee1 = Employee(1000, "John Doe", "Software Engineer", 75000)
employee2 = Employee(1111, "Jane Smith", "Project Manager", 85000)

employees = [employee1, employee2]

total_net_salary = sum(employee.net_salary() for employee in employees)

for employee in employees:
    print(employee)
    print(f"Tax: {employee.calc_tax()}")
    print()  # Add a blank line between employees for better readability