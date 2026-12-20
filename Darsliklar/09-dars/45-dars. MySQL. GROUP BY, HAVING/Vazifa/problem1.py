import os
os.system("cls")

def majority_element(nums: list) -> int:
    if len(nums) == 0:
        return -1
    return max(set(nums), key=nums.count)

nums = [2, 2, 1, 1, 1, 2, 2]
print(majority_element(nums))

print(majority_element([3, 3, 4]))
print(majority_element([1, 1, 2, 2, 2, 3]))
print(majority_element([5, 5, 5, 1, 2]))
print(majority_element([7]))
print(majority_element([]))
