# 1. User Interaction
input('How are you? ') 
print("Great")

# 2. Standalone Variables
name1 = 'Jack'
Salary1 = 24000

name2 = 'Mack'
Salary2 = 26000

# 3. Standalone Function (Defined before use)
def cal_bonus(salary):
    return salary * 0.10

# 4. Using the Standalone Function
print(f"{name1}'s bonus: {cal_bonus(Salary1)}")
print(f"{name2}'s bonus: {cal_bonus(Salary2)}")

# 5. Class Definition (Must use double underscores '__init__')
class Employee:
    def __init__(self, name, salary):  # Fixed: changed _init_ to __init__
        self.name = name
        self.salary = salary
        
    def cal_bonus(self):
        return self.salary * 0.10

# 6. Instantiating the Class (Done after the class is defined)
emp1 = Employee("Jonu", 95000)

# 7. Accessing and printing object data
print(emp1.name)    # Added print() to see the output
print(emp1.salary)  # Added print() to see the output
print(f"{emp1.name}'s bonus: {emp1.cal_bonus()}") # Calling the class method
