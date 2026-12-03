def maxProduct(nums):
    
    largest = nums[0]
    i = 0
    second_largest = None
    j = 0
    for index , num in enumerate(nums):
        if num > largest:
            largest = num
            i = index
    for index , num in enumerate(nums):
        if index!=i:
            if  num >second_largest:
                second_largest = num
                j = index  
    result = (nums[i]-1)*(nums[j]-1)
    return result                  
        
print(maxProduct([10,2,5,2]))            