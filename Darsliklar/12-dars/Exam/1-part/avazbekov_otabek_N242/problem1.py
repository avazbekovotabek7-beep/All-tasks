import os
os.system("cls")

def second_largest(nums: list[int]) -> int | None:
    x = max(nums)
    nums.remove(x)
    for i in nums:
        if i == max(nums):
            return i
            
nums = [4, 1, 8, 5]
print(second_largest(nums))