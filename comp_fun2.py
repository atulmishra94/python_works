# 1. Define the function
def total_exp(**nArgs):
    total = 0
    for key, value in nArgs.items():
        total += value
    return total  # Unindented out of the loop


# 2. Call the function (NO spaces in front)
res4 = total_exp(rent=4000, phone=2000)
print(res4)