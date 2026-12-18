class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        res = ""
        l1, l2 = len(text1), len(text2)
        i, j = 0, 0

        while i < l1 and j < l2:
            if text1[i] == text2[j]:
                res += text1[i]
                i += 1
                j += 1
            else:
                j += 1
        
        return len(res)

        