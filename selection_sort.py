def selection_sort(target_list):
    for i in range(len(target_list)-1):
        minimum = i
        for j in range(i+1, len(target_list)):
            if target_list[j] < target_list[minimum]:
                minimum = j
        """temp = target_list[minimum]
        target_list[minimum] =target_list[i]
        target_list[i] = temp"""
        (target_list[i],target_list[minimum]) = (target_list[minimum],target_list[i])
                   
    return target_list

unsorted_list = [21,13,24,15,12]
sorted_list = selection_sort(unsorted_list)
print(f"The sorted list is {sorted_list}.")

                