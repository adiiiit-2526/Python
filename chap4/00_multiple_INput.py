# 1. Simple Text Input
name = input("Enter your name: ")
print(f"Hello, {name}!")

# 2. Number Input (Converting to int or float)
age = int(input("Enter your age: "))
height = float(input("Enter your height in meters: "))
print(f"You are {age} years old and {height}m tall.")

# 3. Multiple Inputs on One Line
first, last = input("Enter first and last name: ").split()
print(f"First: {first}, Last: {last}")

# 4. Input List of Numbers
numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
print(f"Numbers list: {numbers}")