def total_exp(**nArgs):
    total = 0
    for key, value in nArgs.items():
        total += value
    return total  # Indented outside the loop

res4 = total_exp(rent=4000, phone=2000)
print(res4)  # Output: 6000