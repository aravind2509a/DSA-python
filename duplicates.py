def duplicate(nums):
    return len(nums) != len(set(nums))
    # unq = len(set(nums))
    # if len(nums)== unq:
    #     return False
    # else:
    #     return True
print(duplicate([1, 2, 3, 4]))        