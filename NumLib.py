pip install numpy  //install numpy library

//program
import numpy as np

# Get numerical matrix dimensions
rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

# Get matrix elements
print("Enter matrix elements:")
matrix = []

for i in range(rows):
    row = []
    for j in range(cols):
        value = int(input(f"Enter element [{i}][{j}]: "))
        row.append(value)
    matrix.append(row)

num_array = np.array(matrix)

# Get string array input
n = int(input("\nEnter number of string elements: "))

str_list = []
for i in range(n):
    value = input(f"Enter string element {i+1}: ")
    str_list.append(value)

str_array = np.array(str_list)

# Display original arrays
print("\nNumerical Matrix:")
print(num_array)

print("\nString Array:")
print(str_array)

# 1. Display first three elements
print("\n1. First three elements:")
print("Numerical Matrix:")
print(num_array.flat[:3])
print("String Array:", str_array[:3])

# 2. Display middle elements
print("\n2. Middle elements:")
print("Numerical Matrix:")
print(num_array[rows//2, :] if rows % 2 == 1 else num_array[rows//2-1:rows//2+1, :])
print("String Array:")
print(str_array[(n-1)//2:n//2+1] if n % 2 == 1 else str_array[n//2-1:n//2+1])

# 3. Display last two elements
print("\n3. Last two elements:")
print("Numerical Matrix:")
print(num_array.flat[-2:])
print("String Array:", str_array[-2:])

# 4. Reverse the arrays using slicing
print("\n4. Reversed arrays:")
print("Numerical Matrix:")
print(num_array[::-1, ::-1])
print("String Array:", str_array[::-1])
