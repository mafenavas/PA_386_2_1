import numpy as np

# 1. Create a NumPy array using np.array() function and specify the data type as 'int32.' Print the array and its data type.
arr1 = np.array([1,2,3,4,5,6], dtype= np.int32)
print(arr1)
print(arr1.dtype)

# 2. Create another NumPy array using np.array() with the data type as 'float64.' Print the array and its data type.
arr2 = np.array([1,2,3,4,5,6], dtype= np.float64)
print(arr2)
print(arr2.dtype)

# 3. Create a one-dimensional NumPy array containing the integers from 1 to 5. Print the array.
arr3 = np.array([1,2,3,4,5])
print(arr3)

# 4. Create two NumPy arrays, arr4 and arr5, with any value of your choice. 
# Perform element-wise addition, subtraction, multiplication, and division between these arrays and print the results.
arr4 = np.array([2,4,6,8,10])
arr5 = np.array([3,5,7,9,11])

addition = arr4 + arr5
subtraction = arr4 - arr5
multiplication = arr4 * arr5
division = arr4 / arr5

print("Addition Result:      ", addition)       
print("Subtraction Result:   ", subtraction)   
print("Multiplication Result:", multiplication) 
print("Division Result:      ", division) 

# 5. Calculate the dot product between arr4 and arr5. Print the result.

dot_product = np.dot(arr4, arr5)
print(dot_product)

# 6. Use NumPy to calculate the mean, median, and standard deviation of arr4.
mean_value = np.mean(arr4)      
median_value = np.median(arr4)   
std_deviation = np.std(arr4)  

print(f"Mean: {mean_value}")
print(f"Median: {median_value}")
print(f"Std Dev: {std_deviation:.2f}")

