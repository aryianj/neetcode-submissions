class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hm = {}

        for i in range(len(nums)):
            n = target - nums[i]
            if nums[i] in hm.keys():
                return [hm[nums[i]], i]
            hm[n] = i
        return [-1, -1]