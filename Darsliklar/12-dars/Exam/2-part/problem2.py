def two_product(nums: list[int], target: int) -> list[int]:
    natija = []

    for i in range(len(nums)):
        for l in range(i + 1, len(nums)):
            if nums[i] * nums[l] == target:
                natija.append(i)
                natija.append(l)
    return natija

# Test
nums = [2, 3, 5, 11]
target = 15
print(two_product(nums, target))
# Output: [1, 2]