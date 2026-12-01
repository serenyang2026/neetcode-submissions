class Solution:
    def countBits(self, n: int) -> List[int]:
        res = []
        for i in range(0, n + 1):
            x = i
            count = 0
            while x:
                count += x % 2
                x = x // 2
            res.append(count)
        return res

        