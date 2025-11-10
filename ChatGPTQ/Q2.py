"""Problem:
Write a function has_duplicate(nums) that:

Returns True if any number repeats

Returns False otherwise

You must use a for-else structure — and make it worth using

"""
def has_duplicates(nums):
    for i in range(len(nums)-1):
        if nums[i] == nums[i+1]:
            return True 
    return False
nums = [1,2,3,4,4,5,6]
nums2 = [1,3,6,7,8,10,11]
print(has_duplicates(nums))
print(has_duplicates(nums2))
    