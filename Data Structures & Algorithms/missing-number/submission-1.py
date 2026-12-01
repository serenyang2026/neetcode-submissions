class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)
        res = (n + 1) * n // 2 - sum(nums)
        return res
        