class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if not prices:
            return 0
        buy=-prices[0]
        sell=0
        rest=0

        for i in range(1,len(prices)):
            price=prices[i]

            prevBuy=buy
            prevSell=sell
            prevRest=rest

            buy=max(prevBuy,prevRest-price)
            sell=prevBuy+price
            rest=max(prevRest,prevSell)
        return max(sell,rest)

        