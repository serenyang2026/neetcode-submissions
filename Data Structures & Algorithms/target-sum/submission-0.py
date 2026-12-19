class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        total = sum(nums)

        if abs(total) < abs(target) or (total + target) % 2 != 0:
            return 0
        
        dp = [0] * (target + 1)
        dp[0] = 1

        for n in nums:
            for t in range(n, target + 1):
                dp[t] += dp[t - n]
        return dp[target]
        