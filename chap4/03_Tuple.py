# #  it is like list but immutable 


# | Feature                  | Mutable                            | Immutable                                  |
# | ------------------------ | ---------------------------------- | ------------------------------------------ |
# | **Meaning**              | Can be changed after creation      | Cannot be changed after creation           |
# | **Original object**      | Can be modified                    | Cannot be modified                         |
# | **Memory**               | Usually same object can be updated | A new object is created when value changes |
# | **Element modification** | Possible                           | Not possible                               |
# | **Examples**             | `list`, `dict`, `set`              | `int`, `float`, `str`, `tuple`, `bool`     |
# | **Example**              | `a[0] = 100`                       | `s[0] = 'A'` ❌                            |
# | **Methods**              | Methods can modify the object      | Methods generally return a new object      |
# | **Use case**             | When data needs to change          | When data should remain fixed              |


t1=("Aditya",45,56.877,'f',"ajjubhai")
print(t1)

t2=(2)  # this classified as integeer
print(type(t2))

t3=(2,)   #for single element tuple
print(type(t3))


# Creating a tuple
numbers = (10, 20, 30, 40, 50)

print("Tuple:", numbers)

# Accessing elements
print("First element:", numbers[0])
print("Third element:", numbers[2])

# Negative indexing
print("Last element:", numbers[-1])

# Slicing
print("First 3 elements:", numbers[0:3])

# Length
print("Length:", len(numbers))

# Count
print("Count of 20:", numbers.count(20))

# Index
print("Index of 30:", numbers.index(30))




