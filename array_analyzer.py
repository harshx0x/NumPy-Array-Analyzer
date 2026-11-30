
import numpy as np

# Read the number of elements
n = int(input())

# Read integers and create a NumPy array
numbers = list(map(int, input().split()))
arr = np.array(numbers)

# Display maximum, minimum and mean
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print("Mean:", format(np.mean(arr), ".2f"))

# Display elements at indices 1, 3, 5, ...
print("Elements at indices 1, 3, 5, ...:", arr[1::2])

# Add 5 to every element using vectorization
new_arr = arr + 5
print("Array after adding 5:", new_arr)
