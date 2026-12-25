import os
os.system("cls")
# Sizga butun sonlardan iborat massiv (nums) va bitta maqsad son (target) beriladi. Massiv ichidan
# ko'paytmasi target ga teng bo'ladigan ikkita elementni toping va ularning indekslarini list ko'rinishida
# (o'sish tartibida) qaytaring.

def two_product(nums: list[int], target: int) -> list[int]:
    for d in range(len(nums)):
        for b in range(d + 1, len(nums)):
            if nums[d] * nums[b] == target:
                return [d, b]

nums = [2, 3, 5, 11]
target = 15
print(two_product(nums, target))
# Output: [1, 2]
