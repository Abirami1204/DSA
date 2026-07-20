def Linear_Search(arr,target):
    size = len(arr)
    for i in range(0,size):
        if arr[i] == target:
            return i
    return -1

my_list = [10,23,45,70,11]
target = 700
result = Linear_Search(my_list,target)
print(result)