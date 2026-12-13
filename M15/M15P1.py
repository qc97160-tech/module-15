class Employee:
    def __init__(self, first_name, last_name, salary):
        self.first_name = first_name
        self.last_name = last_name
        self.salary = salary

    def display(self):
        print(f"Employee: {self.first_name} {self.last_name}")
        print(f"Salary: ${self.salary:,.2f}")

    def calc_bonus(self, rate):
        return self.salary * rate

class Manager(Employee):
    def calc_long_term_bonus(self):
        return self.salary * 0.40

employee1 = Employee("Jane", "Smith", 60000)
employee2 = Employee("Tom", "Brown", 52000)
manager1 = Manager("Lisa", "Green", 90000)
manager2 = Manager("Mark", "White", 110000)

for person in [employee1, employee2]:
    person.display()
    print(f"Bonus at 0.10: ${person.calc_bonus(0.10):,.2f}")
    print()

for person in [manager1, manager2]:
    person.display()
    print(f"Bonus at 0.10: ${person.calc_bonus(0.10):,.2f}")
    print(f"Long term bonus: ${person.calc_long_term_bonus():,.2f}")
    print()
