class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #two pointer approach as the left is the lowest and right is highest, so theyt don't overlap
        l, r = 0,1 #left = best day to buy ; right = best day to sell 
        maxProfit = 0 # initialize as 0  wich is the minimum

        while r < len(prices): # dont iterate past the last day

            if prices[l] < prices[r]:# if today the stock is more expensive
                #check if today's profit is better
                todaysProfit = prices[r] - prices[l]
                maxProfit = max(maxProfit, todaysProfit)
            else: # if it isn't then we found a new lower price
                l = r
            #now that we checked today we shift the right pointer to tomorrow
            r+=1 
        return maxProfit