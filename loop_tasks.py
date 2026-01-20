#Use for loop to print numbers 1–100
print("Numbers from 1 to 100:")
for i in range(1, 101):
    print(i, end=" ")
print("\n")

#Use while loop for countdown timer
print("Countdown:")
count = 10
while count > 0:
    print(count)
    count -= 1

#Implement break and continue
print("Break and Continue example:")
for i in range(1, 11):
    if i == 5:
        continue   # skips 5
    if i == 9:
        break      # stops loop at 9
    print(i)

#Iterate over string characters
word = "Intern"
print("Characters in string:")
for ch in word:
    print(ch)

#Generate multiplication table
num = 6
print(f"Multiplication table of {num}:")
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")

# Use range with steps
print("Even numbers from 2 to 20:")
for i in range(2, 21, 2):
    print(i, end=" ")
print("\n")

#Combine loop with conditions
print("Checking even and odd numbers:")
for i in range(1, 11):
    if i % 2 == 0:
        print(i, "is Even")
    else:
        print(i, "is Odd")

#Real-world example: simple login attempts
correct_password = "python123"
attempts = 3

while attempts > 0:
    password = input("Enter password: ")
    if password == correct_password:
        print("Access granted")
        break
    else:
        attempts -= 1
        print("Wrong password. Attempts left:", attempts)

if attempts == 0:
    print("Account locked")