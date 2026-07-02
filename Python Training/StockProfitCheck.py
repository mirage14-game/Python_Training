def maxProfit(prices:list[int]):
    max_profit = 0
    n = len(prices)
    
    for i in range(n):
        for j in range(i+1,n):
            profit = prices[j]-prices[i]
            if profit > max_profit:
                max_profit = profit
    return max_profit
print(maxProfit([4,10,1,3,6]))

# high time complexity
