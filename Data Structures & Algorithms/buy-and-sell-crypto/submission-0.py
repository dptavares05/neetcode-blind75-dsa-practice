class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #define both at revesed edges so they both get prices[0] value
        low = 100
        high = 1  
        max_profit = 0
        current_day = 0

        for i in range(len(prices)):# iterate in the array

            if prices[i] > high:#same for highest
                high = prices[i]

            if prices[i] < low: #find lowest price by updating current lowest if todays price is lower
                low = prices[i]# if so update
            
            if (max_profit < (high - low)):
                max_profit = high - low
        
        return max_profit

        