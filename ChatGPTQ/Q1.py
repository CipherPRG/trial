"""Write a function:

python
Copy
Edit
def find_even(nums):
    ...
Requirements:
Accepts a list of integers

Returns the first even number

If no even number exists, returns "No even number found"

You must use for-else structure"""
def find_even(nums):
        for i in range(len(nums)):
            if nums[i] % 2 == 0:
                return nums[i]
            
        return False
nums = [1,2,4,5,6]
print(find_even(nums))