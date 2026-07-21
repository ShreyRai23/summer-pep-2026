def binary_search(data, target, low, high):
    if low > high:
        return False
    
    mid = (low + high) // 2
    if data[mid] == target:
        return True
    elif data[mid] > target:
        return binary_search(data, target, low, mid - 1)
    else:   
        return binary_search(data, target, mid + 1, high)

array = [1, 2, 3, 4, 5, 6, 7, 8, 9]
print("Enter the target value: ")
target = int(input())
result = binary_search(array, target, 0, len(array) - 1)
print("Target found:", result)
