s=set() #for creating empty dictionary
s1={}  #this is empty dictionary

# | Property                                | Explanation                                        | Example                      |             |
# | --------------------------------------- | -------------------------------------------------- | ---------------------------- | ----------- |
# | **1. Unique elements**                  | Duplicate values are automatically removed         | `{1, 2, 2, 3}` → `{1, 2, 3}` |             |
# | **2. Unordered**                        | Elements don't have a fixed index/order for access | No `s[0]`                    |             |
# | **3. Mutable**                          | We can add or remove elements                      | `s.add(50)`                  |             |
# | **4. No indexing**                      | Elements cannot be accessed using an index         | `s[0]` ❌                     |             |
# | **5. No duplicate values**              | Each value occurs only once                        | `{10, 10, 20}` → `{10, 20}`  |             |
# | **6. Dynamic size**                     | Size can increase or decrease                      | `add()` / `remove()`         |             |
# | **7. Different data types**             | Can contain integers, strings, floats, etc.        | `{10, "hello", 3.5}`         |             |
# | **8. Elements must be immutable**       | Set elements must be hashable                      | `list` ❌, `tuple` ✅          |             |
# | **9. Supports mathematical operations** | Union, intersection, difference, etc.              | `A                           | B`, `A & B` |
# | **10. Empty set uses `set()`**          | `{}` creates an empty dictionary                   | `s = set()`                  |             |


# Creating a set
s = {10, 20, 20, 30, 40, 40}

# Duplicate values are removed
print(s)
# {10, 20, 30, 40}

# Set is mutable
s.add(50)
print(s)

# Cannot use indexing
# print(s[0])       # Error

# Different data types can be stored
s2 = {10, "Hello", 3.14}
print(s2)

# List cannot be an element because list is mutable
# s3 = {[1, 2]}     # Error

# Tuple can be an element because tuple is immutable
s3 = {(1, 2), (3, 4)}
print(s3)