class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for i in range(len(nums)):
            diff = target - nums[i]
            tail = nums[i+1:]
            if diff in tail:
                return [i, (i + 1) + tail.index(diff)]