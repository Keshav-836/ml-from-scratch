import numpy as np
import matplotlib.pyplot as plt

# 1. Create the two vectors
a = np.array([2, 1])
b = np.array([-1, 3])

# 2. Do the math and print
c = a + b
print("a + b =", c)
print("3 * a =", 3 * a)
print("-1 * b =", -1 * b)

# 3. Plot the arrows
plt.quiver(0, 0, 2, 1, angles='xy', scale_units='xy', scale=1, color='blue', label='a')
plt.quiver(0, 0, -1, 3, angles='xy', scale_units='xy', scale=1, color='green', label='b')
plt.quiver(0, 0, 1, 4, angles='xy', scale_units='xy', scale=1, color='red', label='a + b')

# Draw b again starting from the tip of a (tip-to-tail)
plt.quiver(2, 1, -1, 3, angles='xy', scale_units='xy', scale=1, color='green', alpha=0.3)

plt.xlim(-2, 4)
plt.ylim(-1, 5)
plt.grid()
plt.legend()
plt.show()

# 4. Add two vectors using a simple for loop (no NumPy inside)
def my_add(u, v):
    answer = []
    for i in range(len(u)):
        answer.append(u[i] + v[i])
    return answer

# Test on 3 pairs
print("Test 1:", my_add([2, 1], [-1, 3]), "vs", np.array([2, 1]) + np.array([-1, 3]))
print("Test 2:", my_add([0, 0], [5, -2]), "vs", np.array([0, 0]) + np.array([5, -2]))
print("Test 3:", my_add([1, 2, 3], [4, 5, 6]), "vs", np.array([1, 2, 3]) + np.array([4, 5, 6]))

# 5. Find vector length using only **, sum, and square root
def vector_length(v):
    squares = []
    for x in v:
        squares.append(x ** 2)
    return sum(squares) ** 0.5

print("Length of a:", vector_length(a))
print("NumPy length:", np.linalg.norm(a))

