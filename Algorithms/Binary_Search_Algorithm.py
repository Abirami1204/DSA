def binary_search(arr,target):
    size = len(arr)

    start = 0
    end = size-1
    
    while(start <= end):
        mid = (start + end) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] > target:
            end = mid - 1
        elif arr[mid] < target:
            start = mid + 1
    return -1

arr = [10,23,46,50,78,90]
target = 25
position = binary_search(arr,target)
if position != -1:
    print("target founds in: ",position)
else:
    print("target not found")