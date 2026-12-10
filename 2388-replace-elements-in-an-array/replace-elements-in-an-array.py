class Solution:
    def arrayChange(self, nums, operations):
        position = {}

        for i, num in enumerate(nums):
            position[num] = i

        for old, new in operations:
            index = position[old]

            nums[index] = new
            position[new] = index
            del position[old]

        return nums
