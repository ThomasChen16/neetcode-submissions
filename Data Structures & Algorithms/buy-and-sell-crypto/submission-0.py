class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = 0
        sell = 1
        # Would be based on profit (sell - buy)
        maxProfit = 0

        if len(prices) <= 1:
            return 0

        for sell in range(1, len(prices)):
            # prices[sell] is the current selling price
            if prices[buy] > prices[sell]:
                # update buy index to sell index
                buy = sell
            # Only calculate profit when buy is less than sell
            # When buy < sell, profit is negative
            else:
                profit = prices[sell] - prices[buy]
                if profit > maxProfit:
                    maxProfit = profit
            
            sell += 1
        
        return maxProfit

            
            

        