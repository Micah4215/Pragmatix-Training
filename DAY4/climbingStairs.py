def climb(n):
    if n==0 or n==1:
        return 1
    #Dp array
    dp=[0]*(n+1)
    #Init
    dp[0]=1
    dp[1]=1
    #Fill array
    for i in range(2,n+1):
        dp[i]=dp[i-1]+dp[i-2]
    return dp[n]