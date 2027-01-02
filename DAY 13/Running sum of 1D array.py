nums = [2, 4, 6, 8]

for i in range(1, len(nums)):
    nums[i] = nums[i] + nums[i - 1]

print(nums)
