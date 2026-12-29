def second_largest(nums: list[int]) -> int | None:
    x = max(nums)
    nums.remove(x)
    for i in nums:
        if i == max(nums):
            return i
            
        
nums = [3, 9, 1, 7]
print(second_largest(nums))
