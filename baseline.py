print("STUDENT MARKS DATA ANALYSIS")

marks = [78, 85, 90, 65, 72]

print("\nStudent Marks:", marks)

total = sum(marks)
average = total / len(marks)
highest = max(marks)
lowest = min(marks)

print("\nTotal Marks:", total)
print("Average Marks:", average)
print("Highest Mark:", highest)
print("Lowest Mark:", lowest)

passed = 0

for mark in marks:
    if mark >= 40:
        passed += 1

print("Number of Students Passed:", passed)
print("Number of Students Failed:", len(marks) - passed)

print("\nBaseline Assessment Completed!")
