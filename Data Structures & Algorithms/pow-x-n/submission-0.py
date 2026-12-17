class Solution:
    def myPow(self, x: float, n: int) -> float:
        res = 1
        if n > 0:
            while n > 0:
                res *= x
                n -= 1
        elif n < 0:
            n = - n
            while n > 0:
                res *= x
                n -= 1
            res = 1 / res
            
        else:
            return 1
        return res


        