def safe_chai_bill(cups, price_per_cup):
    try:
        # Convert inputs to numbers
        cups = int(cups)
        price_per_cup = float(price_per_cup)

    except ValueError:
        # Handle invalid numeric input
        return "Please enter numbers only."

    # Validate number of cups
    if cups < 1:
        return "Cups must be at least 1"

    # Calculate total bill
    return cups * price_per_cup


# Test cases
print(safe_chai_bill("3", "15"))      # normal text input
print(safe_chai_bill(2, 15))          # normal numbers
print(safe_chai_bill("two", 15))      # invalid input
print(safe_chai_bill(0, 15))          # too few cups

power = 20 ** 2
print(power)
power
first_name= "Atul"
print(first_name)
full_name= first_name +""+"Bhai"

long_dash= "-" * 10
print(long_dash)
ans=len(long_dash)
print(ans)

is_route= True
is_route=False
age= 25
can_vote= age>=18
print(can_vote)
print(age>35)
