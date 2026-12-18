class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        l1, l2 = len(text1), len(text2)

        dp = [[0 for i in range(l2 + 1)] for j in range(l1 + 1)]

        for t1 in range(l1 - 1, -1, -1):
            for t2 in range(l2 - 1, -1, -1):
                if text1[t1] == text2[t2]:
                    dp[t1][t2] = dp[t1 + 1][t2 + 1] + 1
                else:
                    dp[t1][t2] = max(dp[t1 + 1][t2], dp[t1][t2 + 1])
        return dp[0][0]

        