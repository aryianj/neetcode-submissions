class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        i, n = 0, len(nums)

        while i < n:
            if nums[i] == val:
                nums.append(nums.pop(i))
                n -= 1
            else:
                i += 1
        return n