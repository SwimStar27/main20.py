def smallest_missing(arr):
    low = 0
    high = len(arr) - 1
    
    while low <= high:
        mid = (low + high) // 2
        
        if arr[mid] == mid:
            
            low = mid + 1
        else:
           
            high = mid - 1
    
    return low 


print(smallest_missing([0, 1, 2, 4, 5, 6]))