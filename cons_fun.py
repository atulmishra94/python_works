# --- Part 1: Standalone Function ---

# Define the variables first
name1, Salary1 = "Jonu", 95000
name2, Salary2 = "Sara", 80000


def cal_bonus(salary):
    return salary * 0.10


print(f"{name1}'s bonus: {cal_bonus(Salary1)}")
print(f"{name2}'s bonus: {cal_bonus(Salary2)}")


# --- Part 2: Object-Oriented Approach (Class) ---


class Employee:
    # Double underscores on both sides: __init__
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def cal_bonus(self):
        return self.salary * 0.10

    # Optional: Makes print(emp1) display nicely
    def __str__(self):
        return f"Employee(Name: {self.name}, Salary: ${self.salary})"


# Create an employee instance
emp1 = Employee("Jonu", 95000)

# Access attributes and methods
print(f"Name: {emp1.name}")
print(f"Salary: ${emp1.salary}")
print(f"Bonus: ${emp1.cal_bonus()}")

# Print the object directly
print(emp1)