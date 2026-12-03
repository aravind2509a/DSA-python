def majorityElement( nums):
    candidate = None
    count = 0
    for i in nums:
        if count == 0 :
            candidate = i 
            count = 1
        elif i == candidate:
            count+=1
        else:
            count-=1
    return candidate

print(majorityElement(nums = [3, 3, 4, 2, 3, 3, 3]))                