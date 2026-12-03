def remove_dulicate(nums):

    i = 0
    j = 1
    while j < len(nums):
        if nums[i]==nums[j]:
            nums.pop(j)
        else:
            i+=1
            j+=1
    k = len(nums)        
    return k  , nums 
print(remove_dulicate(nums=[0,0,1,1,1,2,2,3,3,4]))
