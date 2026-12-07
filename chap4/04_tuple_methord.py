# Creating a tuple
t = (10, 20, 30, 20, 40, 20)

print("Tuple:", t)


# 1. count()
# Counts how many times a value occurs
print("Count of 20:", t.count(20))


# 2. index()
# Returns the index of the first occurrence
print("Index of 30:", t.index(30))


# 3. len()
# Returns the number of elements
print("Length:", len(t))


# 4. max()
# Returns the largest value
print("Maximum:", max(t))


# 5. min()
# Returns the smallest value
print("Minimum:", min(t))


# 6. sum()
# Returns the sum of all values
print("Sum:", sum(t))


# 7. sorted()
# Returns a NEW sorted list
print("Sorted:", sorted(t))


# 8. tuple()
# Converts another collection into a tuple
a = [1, 2, 3]
print("List to tuple:", tuple(a))


# 9. in
# Checks whether an element exists
print("20 exists:", 20 in t)


# 10. Slicing
# Gets a part of the tuple
print("First 3:", t[0:3])