# string methord are immutable means if we use any of these they will
# return copy of orignal string without changing the original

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


s = "Hello Python"

# ==========================================
# 1. len() - length of string
# ==========================================
print(len(s))                 # 12


# ==========================================
# 2. lower() - convert to lowercase
# ==========================================
print(s.lower())              # hello python


# ==========================================
# 3. upper() - convert to uppercase
# ==========================================
print(s.upper())              # HELLO PYTHON


# ==========================================
# 4. capitalize() - first character uppercase
# ==========================================
print(s.capitalize())         # Hello python


# ==========================================
# 5. title() - first character of every word uppercase
# ==========================================
print(s.title())              # Hello Python


# ==========================================
# 6. swapcase() - upper becomes lower and vice versa
# ==========================================
print(s.swapcase())           # hELLO pYTHON


# ==========================================
# 7. strip() - remove spaces from both sides
# ==========================================
s2 = "   Hello Python   "
print(s2.strip())             # Hello Python


# ==========================================
# 8. lstrip() - remove spaces from left
# ==========================================
print(s2.lstrip())            # Hello Python


# ==========================================
# 9. rstrip() - remove spaces from right
# ==========================================
print(s2.rstrip())            #    Hello Python


# ==========================================
# 10. replace() - replace a string
# ==========================================
print(s.replace("Python", "World"))   # Hello World


# ==========================================
# 11. find() - find position of substring
# ==========================================
print(s.find("Python"))       # 6
print(s.find("Java"))         # -1


# ==========================================
# 12. index() - find position
# ==========================================
print(s.index("Python"))      # 6

# Difference:
# find()  -> returns -1 if not found
# index() -> gives an error if not found


# ==========================================
# 13. count() - count occurrences
# ==========================================
s3 = "banana"
print(s3.count("a"))          # 3


# ==========================================
# 14. startswith() - check starting text
# ==========================================
print(s.startswith("Hello"))  # True


# ==========================================
# 15. endswith() - check ending text
# ==========================================
print(s.endswith("Python"))   # True


# ==========================================
# 16. split() - string to list
# ==========================================
words = s.split()
print(words)                  # ['Hello', 'Python']


# ==========================================
# 17. split() with separator
# ==========================================
data = "apple,banana,mango"
print(data.split(","))        # ['apple', 'banana', 'mango']


# ==========================================
# 18. join() - list to string
# ==========================================
words = ["Hello", "Python"]
print(" ".join(words))        # Hello Python


# ==========================================
# 19. isalpha() - only alphabets
# ==========================================
print("Hello".isalpha())      # True
print("Hello123".isalpha())   # False


# ==========================================
# 20. isdigit() - only digits
# ==========================================
print("12345".isdigit())      # True
print("123a".isdigit())       # False


# ==========================================
# 21. isalnum() - alphabets + numbers
# ==========================================
print("Hello123".isalnum())   # True
print("Hello 123".isalnum())  # False


# ==========================================
# 22. isspace() - only spaces
# ==========================================
print("   ".isspace())        # True
print("Hello".isspace())      # False


# ==========================================
# 23. islower() - check lowercase
# ==========================================
print("hello".islower())      # True


# ==========================================
# 24. isupper() - check uppercase
# ==========================================
print("HELLO".isupper())      # True


# ==========================================
# 25. istitle() - check title case
# ==========================================
print("Hello Python".istitle())  # True


# ==========================================
# 26. center() - center the string
# ==========================================
print("Hello".center(11, "-"))     # ---Hello---


# ==========================================
# 27. zfill() - add zeros to the left
# ==========================================
print("123".zfill(6))          # 000123


# ==========================================
# 28. String slicing
# ==========================================
s = "PYTHON"

print(s[0:3])                 # PYT
print(s[:3])                  # PYT
print(s[3:])                  # HON
print(s[-3:])                 # HON
print(s[::-1])                # NOHTYP


# ==========================================
# 29. Membership: in / not in
# ==========================================
print("Python" in s)          # False
print("Java" not in s)        # True


# ==========================================
# 30. Concatenation
# ==========================================
a = "Hello"
b = "World"

print(a + " " + b)            # Hello World


# ==========================================
# 31. Repeating a string
# ==========================================
print("Hi " * 3)              # Hi Hi Hi


# ==========================================
# 32. ord() - character to ASCII/Unicode
# ==========================================
print(ord("A"))               # 65


# ==========================================
# 33. chr() - number to character
# ==========================================
print(chr(65))                # A