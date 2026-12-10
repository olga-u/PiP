
# | Mode | Purpose | If the file exists |
# |---|---|---|
# | `"r"` | Read | Keeps its contents |
# | `"w"` | Write | Deletes old contents |
# | `"a"` | Append | Adds to the end |
# | `"x"` | Create a new file | Raises `FileExistsError` |

with open("students.txt", "w", encoding="utf-8") as file:
    file.write("Ali\n")
    file.write("Malika\n")
    file.write("Aziza\n")

# - "w" means write. It creates the file if it does not exist.
# - If the file already exists, "w" replaces its contents.
# - \n starts a new line.
# - file is a variable representing the opened file.

with open("students.txt", "r", encoding="utf-8") as file:
    content = file.read()

print(content)

# - "r" means read.
# - read() returns all the file’s contents as one string.
# - content remains available after the file closes.

with open("students.txt", "a", encoding="utf-8") as file:
    file.write("Timur\n")

# "a" means append: add text at the end. It also creates the file if needed.

with open("a.txt", "w", encoding="utf-8") as file:
    file.write("   Ali\n")
    file.write("Malika   \n")
    file.write("  Aziza  \n")

with open("a.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())
# - The loop reads each line separately.
# - strip() removes whitespace from both ends, including the newline.

with open("students.txt", "r", encoding="utf-8") as file:
    students = file.readlines()

print(students)
# Read lines into a list

with open("students.txt", "r", encoding="utf-8") as file:
    students = [line.strip() for line in file]

print(students)
# To get a list without the newline characters:

# 6. Write numbers, then read them and calculate an average
marks = [75, 82, 91]

# Write: convert each number to a string.
with open("marks.txt", "w", encoding="utf-8") as file:
    for mark in marks:
        file.write(str(mark) + "\n")

# Read: convert each line back to an integer.
with open("marks.txt", "r", encoding="utf-8") as file:
    saved_marks = [int(line.strip()) for line in file]

average = sum(saved_marks) / len(saved_marks)
print("Average:", average)

# 7. Handle a missing file
try:
    with open("missing.txt", "r", encoding="utf-8") as file:
        print(file.read())
except :
    print("The file does not exist. Check its name and location.")

# 8. Use JSON to save and load a dictionary

import json

student = {
    "name": "Ali",
    "age": 20,
    "marks": [75, 82, 91]
}

# Export: save the dictionary to a file.
with open("student.json", "w", encoding="utf-8") as file:
    json.dump(student, file, indent=4)

# Import: read the dictionary back.
with open("student.json", "r", encoding="utf-8") as file:
    loaded_student = json.load(file)

print(loaded_student["name"])  # Ali
print(loaded_student["marks"])  # [75, 82, 91]