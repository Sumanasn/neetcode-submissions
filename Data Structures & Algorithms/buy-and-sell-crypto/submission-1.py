class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit=0
        min_price=prices[0]

        for p in prices[1:]:
            diff=p-min_price
            max_profit=max(max_profit,diff)
            min_price=min(min_price,p)
        return max_profit
        