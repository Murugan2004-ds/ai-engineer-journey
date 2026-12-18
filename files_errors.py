with open("notes.txt","w") as f:
    f.write("Learing Python\n")
    f.write("Day 10\n")

with open("notes.txt","r")as f:
    for line in f:
        print(line.strip())

try:
    number = int(input("Enter a number: "))
    print(10/number)
except ValueError:
    print("Please enter a valid number")
except ZeroDivisionError:
    print("Cannot divide by zero")                    