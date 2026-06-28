def merge_sort(target_list):
    if len(target_list) <= 1:
        return target_list
    
    mid = (len(target_list)//2)
    l = merge_sort(target_list[:mid])
    r = merge_sort(target_list[mid:])
    
    res = merge(l,r)
    return res

def merge(first_list, second_list):
    (m,n) = (len(first_list), len(second_list))
    
    (third_list,i,j,k) = ([],0,0,0)
    
    while k < m + n:
        if i == m:
            third_list.extend(second_list[j:])
            k = k + (n-j)
        elif j == n:
            third_list.extend(first_list[i:])
            k = k + (n-i)
        elif first_list[i] < second_list[j]:
            third_list.append(first_list[i])
            k = k + 1
            i = i + 1
        else:
            third_list.append(second_list[j])
            k = k + 1
            j = j + 1
    return third_list

unsorted_list = [21,13,24,15,12]
sorted_list = merge_sort(unsorted_list)
print(f"The sorted list is{sorted_list}.")

    