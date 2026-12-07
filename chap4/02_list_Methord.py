#list methrod are mutable 
# changes are donr in actual list and thre is also return type of it

# Python List Methods

# Creating a list
numbers = [10, 20, 30, 40, 50]

print("Original list:", numbers)


# 1. append()
# Adds one element at the end of the list
numbers.append(60)
print("After append:", numbers)


# 2. insert()
# Adds an element at a particular index
numbers.insert(2, 25)
print("After insert:", numbers)


# 3. extend()
# Adds multiple elements to the end of the list
numbers.extend([70, 80, 90])
print("After extend:", numbers)


# 4. remove()
# Removes the first occurrence of a value
numbers.remove(25)
print("After remove:", numbers)


# 5. pop()
# Removes and returns an element
# If no index is given, it removes the last element
x = numbers.pop()
print("Popped element:", x)
print("After pop:", numbers)


# 6. pop(index)
# Removes an element from a particular index
x = numbers.pop(1)
print("Popped element at index 1:", x)
print("After pop(1):", numbers)


# 7. index()
# Returns the index of the first occurrence of a value
pos = numbers.index(40)
print("Index of 40:", pos)


# 8. count()
# Counts how many times a value occurs
numbers.append(40)
numbers.append(40)
print("Count of 40:", numbers.count(40))


# 9. sort()
# Sorts the list in ascending order
numbers.sort()
print("After sort:", numbers)


# 10. reverse()
# Reverses the list
numbers.reverse()
print("After reverse:", numbers)


# 11. copy()
# Creates a copy of the list
new_list = numbers.copy()
print("Copied list:", new_list)


# 12. clear()
# Removes all elements from the list
new_list.clear()
print("After clear:", new_list)
