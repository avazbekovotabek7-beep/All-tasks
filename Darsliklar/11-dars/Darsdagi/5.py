import os
os.system("cls")

def remove_element(nums: list[int], val: int) -> list[int]:
    while val in nums:
        nums.remove(val)
    return nums

nums = [3, 2, 2, 3]
val = 3
print(remove_element(nums, val))