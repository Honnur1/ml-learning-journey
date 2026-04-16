import numpy as np

arr=np.array([10,20,30,40,50,])
print(arr)
print(arr[1:4])
print(arr > 30)
print(arr[arr>30])

# reshape concept 

arr=np.arange(10,50,10) # prints array ( start, stop, step)
print(arr)
print(arr.reshape(2,-1)) # reshape the array to 2 rows and as many colomns as needed (-1 means infer the number of colomns)


# Axis Concept
arr=np.array([[1,2,3],
               [4,5,6]])

print(arr +10) # add 10 to each element of the array
print(np.sum(arr,axis=0)) # sum of columns [5 7 9]
print(np.sum(arr,axis=1)) # sum of rows [6 15]
print(arr.flatten()) # flatten the array to 1D [1 2 3 4 5 6]



import numpy as np

# Step 1: Create data (marks of 5 students in 3 subjects)
marks = np.array([
    [85, 78, 92],
    [70, 65, 80],
    [90, 88, 95],
    [60, 55, 70],
    [75, 85, 78]
])

print(marks.shape)

print("Marks:\n", marks)

# Step 2: Total marks per student
total = np.sum(marks, axis=1)
print("\nTotal Marks:", total)

# Step 3: Average marks per student
average = np.mean(marks, axis=1)
print("\nAverage Marks:", average)

# Step 4: Highest & Lowest marks
print("\nHighest Marks:", np.max(marks))
print("Lowest Marks:", np.min(marks))

# Step 5: Students who passed (average >= 70)
passed = average >= 70
print("\nPassed Students:", passed)

# step 6 : Flatten the marks array to 1D
print("\nFlattened Marks:", marks.flatten())

print(np.sort(marks, axis=0))
print(np.sort(marks, axis=1))