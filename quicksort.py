def quicksort(L,l,r):
    if r - l <= 0 :
        return L
    
    (pivot,lower,upper) = (L[0],l+1,l+1)
    
    for i in range(l+1,r):
        if L[i] > pivot:
            upper = upper + 1
        else:
            (L[lower],L[i]) = (L[i],L[lower])
            lower = lower + 1
            upper = upper + 1
            
    L[l],L[lower-1] = L[lower-1],L[l]
    lower = lower - 1
    
    quicksort(L,l,lower)
    quicksort(L,lower+1,upper)
    
    return L

unsorted_list = [21,13,24,15,12]
sorted_list = quicksort(unsorted_list,0,len(unsorted_list))
print(f"The unsorted_list after in-place quicksort is:{unsorted_list}.")
print(f"The sorted list is{sorted_list}.")