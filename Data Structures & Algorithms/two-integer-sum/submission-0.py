class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        note = {}
        for i in range(len(nums)):
            need = target - nums[i]
            if need in note:
                return [note[need], i]
            note[nums[i]] = i