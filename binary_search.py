
def binary_search(sorted_list, target):
    
    if sorted_list == []:
        return False
    
    mid = len(sorted_list)//2
    
    if sorted_list[mid] == target:
        return True
    elif target < sorted_list[mid]:
        return binary_search(sorted_list[:mid],target)
    else:
        return binary_search(sorted_list[mid+1:],target)
    
    
result = binary_search([12,23,45,67,89],89)
print(result)