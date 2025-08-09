#Create a student dict with keys: name (str), age (int), courses (list). 
# Print a sentence using f-strings: 
# "Student <name> is <age> years old and is enrolled in <second_course>."

students = {"name": "Ali", "age": 5, "courses": ["Math", "Science", "History"]}

print(f"Student {students['name']} is {students['age']} years old and is enrolled in {students['courses'][1]}.")