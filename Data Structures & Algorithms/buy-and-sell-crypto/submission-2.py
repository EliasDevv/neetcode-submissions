class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        l,r = 0,1

        while r < len(prices):
            current_profit = 0
            if prices[l] > prices[r]:
                l=r

            else:
                current_profit = prices[r] - prices[l]

            profit = max(current_profit, profit)
            r +=1
        return profit