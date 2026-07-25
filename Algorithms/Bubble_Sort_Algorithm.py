def bubble_sort(arr):
    n = len(arr)
    for passes in range(0,n):
        for j in range(0,(n-1)-passes):
            if arr[j] > arr[j+1]: ##ascending order, arr[j] < arr[j+1] => descending order
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr
#arr = [11,25,34,90,120,22]
#edge cases
#arr = [1]
#arr = []
#arr = [5,4,3,2,1]
arr = [1,2,3,4,5,2]
sorted_arr = bubble_sort(arr)
print("sorted:",sorted_arr)