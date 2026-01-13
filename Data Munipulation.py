import numpy as np

a = np.arange(1, 100, 4)
print(a)

zeros = np.zeros(5)
print(zeros)

ones = np.ones(5)
print(ones)

arr = np.array([10, 20, 30, 40])
print(arr)

arr = np.array([1, 2, 3, 4])

print(arr.size)
print(arr.dtype)
print(arr.shape)

arr = arr.reshape(2, 2)
print(arr)


# 1. Create the array [5, 10, 15, 20, 25] and print the first element
arr = np.array([5, 10, 15, 20, 25])
print("First element:", arr[0])

# 2. Print the last element
print("Last element:", arr[-1])

# 3. Print elements from index 1 to 3
# Note: In slicing [1:4], index 4 is excluded, so it prints indices 1, 2, and 3
print("Elements from index 1 to 3:", arr[1:4])

# 4. Change the value 10 to 100 and print the array
# The value 10 is at index 1
arr[1] = 100
print("Updated array:", arr)


arr1 = np.array([1, 2, 3, 4, 5])
arr_plus_10 = arr1 + 10
# Result: [11, 12, 13, 14, 15]
print("Array after adding 10:", arr_plus_10)
arr_squared = arr1 ** 2

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
sum_arr = a + b
# Result: [5, 7, 9]
print("Sum of two arrays:", sum_arr)
print("Array squared:", arr_squared)

diff_arr = a - b
# Result: [-3, -3, -3]
print("Difference of two arrays:", diff_arr)

arr = np.array([3, 6, 9, 12])
min_val = np.min(arr)
# Result: 3
print("Minimum value in the array:", min_val)
max_val = np.max(arr)
print("Maximum value in the array:", max_val)

sum_val = np.sum(arr)
print("Sum of all elements in the array:", sum_val)

average = np.mean(arr)
print("Average of all elements in the array:", average)

arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print("even numbers in the array:", arr[arr % 2 == 0])

replaced_arr = np.where(arr > 10, 10, arr)
