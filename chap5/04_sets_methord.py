# ==========================================
#           PYTHON SET BASICS
# ==========================================

# 1. Creating a set
s = {10, 20, 30, 40, 50}

print("Original Set:")
print(s)


# 2. Duplicate values are automatically removed
s = {10, 20, 20, 30, 30, 40}

print("\nSet after removing duplicates:")
print(s)


# 3. Adding one element
s.add(50)

print("\nAfter add():")
print(s)


# 4. Adding multiple elements
s.update([60, 70, 80])

print("\nAfter update():")
print(s)


# 5. Removing an element
s.remove(50)

print("\nAfter remove():")
print(s)


# 6. discard() removes an element
# Unlike remove(), discard() does not give an error
# if the element does not exist
s.discard(100)

print("\nAfter discard():")
print(s)


# 7. Checking whether an element exists
if 30 in s:
    print("\n30 is present in the set")


# 8. Length of set
print("\nNumber of elements:")
print(len(s))


# 9. Loop through set
print("\nElements of set:")
for x in s:
    print(x)


# ==========================================
#        SET MATHEMATICAL OPERATIONS
# ==========================================

A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7, 8}

print("\nA =", A)
print("B =", B)


# 10. Union
# All elements from both sets
print("\nUnion:")
print(A | B)

# Can also use union()
print(A.union(B))


# 11. Intersection
# Common elements in both sets
print("\nIntersection:")
print(A & B)

# Can also use intersection()
print(A.intersection(B))


# 12. Difference
# Elements present in A but not in B
print("\nDifference A - B:")
print(A - B)

print("\nDifference B - A:")
print(B - A)


# 13. Symmetric Difference
# Elements that are not common
print("\nSymmetric Difference:")
print(A ^ B)


# ==========================================
#          OTHER SET OPERATIONS
# ==========================================

# 14. Copy a set
C = A.copy()

print("\nCopied Set:")
print(C)


# 15. Check if one set is subset of another
X = {1, 2}
Y = {1, 2, 3, 4}

print("\nIs X a subset of Y?")
print(X.issubset(Y))


# 16. Check if one set is superset of another
print("\nIs Y a superset of X?")
print(Y.issuperset(X))


# 17. Check if two sets are disjoint
# True means they have no common elements
P = {1, 2}
Q = {5, 6}

print("\nAre P and Q disjoint?")
print(P.isdisjoint(Q))


# 18. Remove all elements
C.clear()

print("\nAfter clear():")
print(C)