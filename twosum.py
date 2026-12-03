def twoSum( nums, target):
    

    for i , n in enumerate(nums):
        diff = target - n
        for j, value in enumerate(nums):
            if value == diff and j!= i:
                return[i,j]
            
nums = [2,7,11,15]  
target = 9 

print(twoSum(nums=nums,target=target))
