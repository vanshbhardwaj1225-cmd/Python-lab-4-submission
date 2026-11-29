import numpy as np

n = int(input().strip())
arr = np.array(list(map(int, input().split())), dtype=float)

print(f"Max: {np.max(arr):.2f}")
print(f"Min: {np.min(arr):.2f}")
print(f"Mean: {np.mean(arr):.2f}")
print("Indices 1, 3, 5, ...:", arr[1::2])
print("Plus 5:", arr + 5)