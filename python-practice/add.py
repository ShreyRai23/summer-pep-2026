"""
P- 1
Write a Python function that takes two three-dimensional numeric data sets and adds them componentwise. 
"""
def add_3d_arrays(arr1, arr2):
    if not arr1 or not arr2 or len(arr1) != len(arr2):
        raise ValueError("Arrays must have the same dimensions")

    result = []
    for i in range(len(arr1)):
        row = []
        for j in range(len(arr1[i])):
            col = []
            for k in range(len(arr1[i][j])):
                col.append(arr1[i][j][k] + arr2[i][j][k])
            row.append(col)
        result.append(row)
    return result

arr1 = [
    [[1, 2, 3], [4, 5, 6]],
    [[7, 8, 9], [10, 11, 12]]
]
arr2 = [
    [[13, 14, 15], [16, 17, 18]],
    [[19, 20, 21], [22, 23, 24]]
]
result = add_3d_arrays(arr1, arr2)
print(result)