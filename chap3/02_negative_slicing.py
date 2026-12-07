s = "PYTHON"

# String:
# Index:      0    1    2    3    4    5
# Character:  P    Y    T    H    O    N
# Negative:  -6   -5   -4   -3   -2   -1


# 1. Accessing characters using negative index
print(s[-1])          # N
print(s[-2])          # O
print(s[-3])          # H


# 2. Negative start and negative stop
print(s[-4:-1])       # THO


# 3. Negative start and positive stop
print(s[-4:5])        # THO


# 4. Positive start and negative stop
print(s[1:-1])        # YTHO


# 5. Negative start, no stop
print(s[-3:])         # HON


# 6. No start, negative stop
print(s[:-2])         # PYTH


# 7. Reverse the complete string
print(s[::-1])         # NOHTYP


# string[start : stop : step]


# start → where to begin
# stop → where to stop (not included)
# step → how many positions to move
# step = +1 → move left to right
# step = -1 → move right to left
# Negative index → count from the right

# [::-1] → reverse the string


# 8. Reverse with negative indices
print(s[-1:-7:-1])    # NOHTYP


# 9. Reverse only part of the string
print(s[-2:-5:-1])    # OHT


# 10. Negative step of -2
print(s[::-2])         # NHP


# 11. Negative step of -3
print(s[::-3])         # NT


# 12. Negative stop with negative step
print(s[-1:-4:-1])    # NOH


# 13. Positive indices but negative step
print(s[5:1:-1])      # NOHT


# 14. Wrong direction
# Default step is +1, so it cannot move from -1 to -4
print(s[-1:-4])        # ""


# 15. Correct direction using -1 step
print(s[-1:-4:-1])     # NOH