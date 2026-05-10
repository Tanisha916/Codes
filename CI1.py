import numpy as np


# -----------------------------
# Fuzzy Set Operations
# -----------------------------

# Union of two fuzzy sets
def union(A, B):
    return np.maximum(A, B)


# Intersection of two fuzzy sets
def intersection(A, B):
    return np.minimum(A, B)


# Complement of a fuzzy set
def complement(A):
    return 1 - A


# Difference of two fuzzy sets
def difference(A, B):
    return np.maximum(A - B, 0)


# Cartesian Product of two fuzzy sets
def cartesian_product(A, B):
    return np.outer(A, B)


# Max-Min Composition of two fuzzy relations
def max_min_composition(R1, R2):
    rows = R1.shape[0]
    cols = R2.shape[1]

    result = np.zeros((rows, cols))

    for i in range(rows):
        for j in range(cols):
            result[i][j] = np.max(np.minimum(R1[i, :], R2[:, j]))

    return result


# -----------------------------
# Main Program
# -----------------------------

# Define fuzzy sets
A = np.array([0.2, 0.4, 0.7, 0.8])
B = np.array([0.1, 0.8, 0.2, 0.3])

# Perform operations
union_result = union(A, B)
intersection_result = intersection(A, B)
complement_result = complement(A)
difference_result = difference(A, B)

# Cartesian products
R1 = cartesian_product(A, B)
R2 = cartesian_product(B, A)

# Max-Min Composition
composition_result = max_min_composition(R1, R2)

# -----------------------------
# Display Results
# -----------------------------

print("Fuzzy Set A :", A)
print("Fuzzy Set B :", B)

print("\nUnion of A and B:")
print(union_result)

print("\nIntersection of A and B:")
print(intersection_result)

print("\nComplement of A:")
print(complement_result)

print("\nDifference of A and B:")
print(difference_result)

print("\nCartesian Product of A and B (R1):")
print(R1)

print("\nCartesian Product of B and A (R2):")
print(R2)

print("\nMax-Min Composition of R1 and R2:")
print(composition_result)
