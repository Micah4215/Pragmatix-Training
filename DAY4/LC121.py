def maxProfit(self, prices):
    minPrice=prices[0]
    maxProfit=0

    for i in range(1,len(prices)):
        currPrice=prices[i]
        #Selling today
        profit=currPrice-minPrice
        #Max profit
        maxProfit=max(maxProfit,profit)
        #Buying price
        minPrice=min(minPrice,currPrice)
    return maxProfit