class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        res = ""

        for t1 in text1:
            for t2 in text2:
                if t1 == t2:
                    res += t1
        
        return len(res)

        