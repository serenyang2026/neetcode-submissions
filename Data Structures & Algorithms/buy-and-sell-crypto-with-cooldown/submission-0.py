class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)

        if n <= 1:
            return 0
        hold = [0] * n
        nohold = [0] * n

        hold[0] = - prices[0]
        hold[1] = max(- prices[0], - prices[1])

        nohold[0] = 0
        nohold[1] = max(0, prices[1] - prices[0])

        for i in range(2, n):
            hold[i] = max(hold[i-1], nohold[i-2] - prices[i])
            nohold[i] = max(nohold[i-1], hold[i-1] + prices[i])
        
        return nohold[-1]
        