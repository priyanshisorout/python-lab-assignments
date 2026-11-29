import numpy as np

n = int(input("Enter n: "))
numbers = list(map(int, input("Enter numbers: ").split()))

arr = np.array(numbers)

print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print("Mean:", format(np.mean(arr), ".2f"))
print("Elements at indices 1, 3, 5:", arr[1::2])

result = arr + 5
print("Array after adding 5:", result)