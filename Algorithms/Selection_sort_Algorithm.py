#mytry
# def selection_sort(lst):  
#     # Your code goes here
#     n = len(lst)
    
#     for passes in range(0,n-1):
#         min = lst[passes]
#         actual_index = passes
#         for j in range(passes,n):
#             if lst[j] < min:
#                 min = lst[j]
#                 actual_index = j
#         if passes != actual_index:
#             lst[passes],lst[actual_index] = lst[actual_index],lst[passes]
#     return lst 

#tuitor try
def selection_sort(lst):
    # Your code goes here
    n = len(lst)
    for passes in range(n-1):
        min_index = passes
        for j in range(passes+1,n):
            if lst[j] < lst[min_index]:
                min_index = j
        lst[passes],lst[min_index]=lst[min_index],lst[passes]

    return lst

#arr = [5,2,4,3,2,1]
#arr = [1]
#arr = []
#arr = [1,2,3,4,5]
#arr = [5,4,3,2,1]
#arr = [2,2,2,2]
arr = [12,25,11,34,90,22]
sorted_lst = selection_sort (arr)
print(sorted_lst)