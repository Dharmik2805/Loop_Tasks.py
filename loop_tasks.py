# loop_tasks.py
# Internship Task 4: Loops & Iterations

# 1. For loop to print numbers 50-150
print("Numbers from 50 to 150:")
for num in range(50, 151):
    print(num, end=' ')
print("\n")

# 2. While loop for countdown timer
print("Countdown from 5 to 1:")
timer = 5
while timer > 0:
    print(timer, end=' ')
    timer -= 1
print("\nLiftoff!\n")

# 3. Demonstrate break and continue
print("Using break and continue in a loop:")
for n in range(1, 15):
    if n == 10:
        print("Stopping at 10")
        break  # stops loop
    if n % 3 == 0:
        continue  # skips multiples of 3
    print(n, end=' ')
print("\n")

# 4. Iterate over string characters
my_word = "Internship"
print("Characters in the word:", my_word)
for letter in my_word:
    print(letter, end=' ')
print("\n")

# 5. Generate multiplication table for 7
print("Multiplication Table of 7:")
for i in range(1, 11):
    print(f"7 x {i} = {7*i}")
print("\n")

# 6. Using range with steps
print("Even numbers from 2 to 20:")
for i in range(2, 21, 2):
    print(i, end=' ')
print("\n")

# 7. Combine loop with conditions
print("Numbers divisible by 4 but not by 8 from 1 to 50:")
for i in range(1, 51):
    if i % 4 == 0 and i % 8 != 0:
        print(i, end=' ')
print("\n")

# 8. Real-world example: Checking attendees in a class
print("Class Attendance Example:")
students = ["Riya", "Arjun", "Sara", "Vivaan"]
for student in students:
    if student == "Sara":
        print(f"{student} is absent today")
        continue
    print(f"{student} is present")
print("\nAttendance checked for all students!")