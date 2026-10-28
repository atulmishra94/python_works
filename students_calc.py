students = {
    "Aarav": [85, 90, 78],
    "Priya": [72, 68, 75],
    "Rohan": [45, 52, 48],
    "Sneha": [95, 92, 98],
    "Manish": [60, 65, 70]
}

# Variables for finding topper and class average
highest_average = 0
topper_name = ""
total_average = 0

print("=== Student Averages ===")

# Loop through each student
for name, scores in students.items():

    # Calculate average
    average = sum(scores) / len(scores)

    # Classify student
    if average >= 80:
        status = "Topper"
    elif average >= 60:
        status = "Pass"
    else:
        status = "Needs improvement"

    # Print student's average and status
    print(f"{name}: {average:.2f} - {status}")

    # Check for highest average
    if average > highest_average:
        highest_average = average
        topper_name = name

    # Add average to total
    total_average += average


# Calculate class average
class_average = total_average / len(students)

print()
print("=== Class Summary ===")

# Print topper
print(f"Topper: {topper_name} - {highest_average:.2f}")

# Print class average
print(f"Class Average: {class_average:.2f}")