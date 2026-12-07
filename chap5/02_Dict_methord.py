# ==========================================
#        PYTHON DICTIONARY BASICS
# ==========================================


# 1. Creating a dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "branch": "CSE",
    "marks": 85
}

print("Original Dictionary:")
print(student)


# 2. Accessing values using keys , key must be present o/w error
print("\nAccessing Values:")
print(student["name"])
print(student["age"])

# get() can also be used to access a value if not present give none as output
print(student.get("marks"))


# 3. Adding a new key-value pair
student["city"] = "Ahmedabad"

print("\nAfter Adding City:")
print(student)


# 4. Updating an existing value
student["age"] = 21

print("\nAfter Updating Age:")
print(student)


# 5. Adding multiple values using update()
student.update({
    "phone": "9876543210",
    "semester": 3
})

print("\nAfter update():")
print(student)


# 6. Getting all keys
print("\nKeys:")
print(student.keys())


# 7. Getting all values
print("\nValues:")
print(student.values())


# 8. Getting all key-value pairs
print("\nItems:")
print(student.items())


# 9. Checking if a key exists
print("\nChecking Keys:")

if "name" in student:
    print("Name is present")

if "email" not in student:
    print("Email is not present")


# 10. Finding length of dictionary
print("\nNumber of Items:")
print(len(student))


# 11. Loop through only keys
print("\nAll Keys:")
for key in student:
    print(key)


# 12. Loop through keys and values
print("\nKeys and Values:")
for key, value in student.items():
    print(key, ":", value)


# 13. Removing an item using pop()
student.pop("phone")

print("\nAfter pop():")
print(student)


# 14. Removing the last inserted item using popitem()
student.popitem()

print("\nAfter popitem():")
print(student)


# 15. Copying a dictionary
new_student = student.copy()

print("\nCopied Dictionary:")
print(new_student)


# 16. Checking if dictionary is empty
if len(student) == 0:
    print("\nDictionary is empty")
else:
    print("\nDictionary is not empty")


# 17. Clearing the dictionary
student.clear()

print("\nAfter clear():")
print(student)