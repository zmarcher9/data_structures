def find_unique_ON_ON(arr):
    seen = {}
    for num in arr:
        if num in seen:
            seen[num] += 1
        else:
            seen[num] = 1
    for num, count in seen.items():
        if count == 1:
            return num
    return None

def find_unique_ON_O1(arr):
    if not arr:
        return None
    total_sum = sum(arr)
    unique_sum = sum(set(arr))
    return 2 * unique_sum - total_sum

arr1 = [7,6,4,6,7,4,2]
arr2 = [3,2,-1,-5,-1,2,3]
arr3 = []

print("Testing find_unique_ON_ON")
print(find_unique_ON_ON(arr1))
print(find_unique_ON_ON(arr2))
print(find_unique_ON_ON(arr3))

print("Testing find_unique_ON_O1")
print(find_unique_ON_O1(arr1))
print(find_unique_ON_O1(arr2))
print(find_unique_ON_O1(arr3))
