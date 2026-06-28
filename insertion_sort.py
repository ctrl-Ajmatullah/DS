def insertion_sort(target_list):
    
    for i in range(1 ,len(target_list)):
        j = i
        while j > 0 and (target_list[j] < target_list[j-1]):
            (target_list[j],target_list[j-1])=(target_list[j-1],target_list[j])
            j = j - 1
            
    return target_list

unsorted_list = [21,13,24,15,12]
sorted_list = insertion_sort(unsorted_list)
print(f"The sorted list is {sorted_list}.")