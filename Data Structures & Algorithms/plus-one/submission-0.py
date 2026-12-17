class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        n = len(digits)
        pow = 0
        num = 0
        res = []
        for i in range(n-1, -1, -1):
            num += digits[i] * 10 ** pow
            pow += 1
        new_num = num + 1
        while new_num > 0:
            digit = new_num  % 10
            res.append(digit)
            new_num //= 10
        
        res.reverse()
        return res


            