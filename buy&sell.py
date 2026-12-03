def maxProfit(prices):
    min_price = prices[0]
    profit = 0 
    for i in range(len(prices)):
        if prices[i] < min_price:
            min_price = prices[i]
        elif prices[i] - min_price > profit : 
            profit = prices[i] - min_price    
        

    return profit                        


print(maxProfit([7, 6, 4, 3, 1]))
