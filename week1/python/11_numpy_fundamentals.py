"""
P11 — NumPy fundamentals
Requires: pip install numpy
Run: python 11_numpy_fundamentals.py
"""

import numpy as np

# 1. Create arrays
speeds = np.array([40, 50, 60, 70])
print("Speeds:", speeds)
zeros = np.zeros(3)
ones = np.ones((2, 3))
sequence = np.arange(0, 10, 2)
print("Zeros:", zeros)
print("Ones:\n", ones)
print("Sequence:", sequence)

# 2. Inspect array properties
print("Shape:", speeds.shape)
print("Dimensions:", speeds.ndim)
print("Data type:", speeds.dtype)
print("Number of elements:", speeds.size)

# 3. Indexing and slicing
print("First speed:", speeds[0])
print("Last two speeds:", speeds[-2:])
speeds[0] = 45
print("After update:", speeds)

# 4. Elementwise operations (not ordinary Python list concatenation)
print("Speeds + 10:", speeds + 10)
print("Speeds in m/s:", speeds / 3.6)
print("Above 55:", speeds > 55)

# 5. Vectorized operations
distances = np.array([100, 150, 200, 250])
times = np.array([2, 3, 4, 5])
average_speeds = distances / times
print("Average speeds:", average_speeds)

# 6. Broadcasting: a scalar is applied to each array element
normalized = (speeds - speeds.mean()) / speeds.std()
print("Normalized speeds:", normalized)

# 7. Matrix-vector operation
transform = np.array([[1, 2], [3, 4]])
point = np.array([5, 6])
print("Matrix-vector product:", transform @ point)

# Quick self-check:
# A. Create a NumPy array containing five lap times.
# B. Find its mean, maximum and minimum.
# C. Multiply every element by 1.1.
# D. What is the shape of np.ones((3, 2))?
