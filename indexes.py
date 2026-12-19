def get_indexes(arr, target):
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] + arr[j] == target:
                return [i, j]
    return [-1, -1]

arr = [1, 5, 3, 8, 11]
target = 14

indexes = get_indexes(arr, target)
print(indexes)
