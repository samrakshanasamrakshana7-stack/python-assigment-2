# List Creation

age_list = [24, 25, 26, 27, 28]

name_list = ["Arun", "Priya", "Kavin", "Divya", "Rahul"]

print("Age List:", age_list)
print("Name List:", name_list)

# List Operations

name_list.append("Yazhini")
print("After Append:", name_list)

age_list.insert(2, 30)
print("After Insert:", age_list)

name_list.remove("Yazhini")
print("After Remove:", name_list)

age_list.pop()
print("After Pop:", age_list)

age_list.extend([29, 30, 26])
print("After Extend:", age_list)

age_list.sort(reverse=True)
print("Descending Order:", age_list)

print("Maximum Age:", max(age_list))
print("Minimum Age:", min(age_list))
print("Sum of Ages:", sum(age_list))

# Accessing List Elements

print("First Element:", name_list[0])

print("Last Element:", name_list[-1])

print("Elements from Index 2 to 4:", name_list[2:5])

print("Reverse Order:", name_list[::-1])
# Dictionary Creation

student_marks = {
    "Arun": 85,
    "Priya": 90,
    "Kavin": 75,
    "Divya": 88,
    "Rahul": 92
}

print("Student Marks:", student_marks)
# Access Specific Student Mark

print("Arun's Mark:", student_marks["Arun"])
# Add New Student

student_marks["Janani"] = 80

print("After Adding Janani:", student_marks)


# Update Student Mark

student_marks["Arun"] = 82

print("After Updating Arun's Mark:", student_marks)
# Dictionary Methods

print("All Student Names:", student_marks.keys())

print("All Student Marks:", student_marks.values())

print("Student Name and Marks:", student_marks.items())
# Sets Operations

my_set = {'a', 'e', 'i', 'o', 'u', 'a', 'a', 'i'}

print("My Set:", my_set)
print("Number of Elements:", len(my_set))

# Modifying Set


# Set Union and Intersection

set1 = {1, 3, 5, 7, 9}

set2 = {2, 3, 5, 8, 10}

print("Set 1:", set1)
print("Set 2:", set2)

print("Union:", set1.union(set2))

print("Intersection:", set1.intersection(set2))
# my_set[4] = 's'
# my_set[4] = 's'
# my_set[4] = 's'
# Set Union and Intersection

set1 = {1, 3, 5, 7, 9}
set2 = {2, 3, 5, 8, 10}

print("Set 1:", set1)
print("Set 2:", set2)

print("Union:", set1.union(set2))

print("Intersection:", set1.intersection(set2))
# Performance Category Program

score = int(input("Enter your score (0 to 10): "))

if score < 0 or score > 10:
    print("Invalid Score! Enter between 0 and 10.")

elif score > 7:
    print("Above Average: Excellent performance!")

elif score >= 4:
    print("Average: Good effort! Keep practicing.")

else:
    print("Below Average: Need to improve your performance.")

