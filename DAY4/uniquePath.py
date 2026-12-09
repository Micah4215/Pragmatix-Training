#LC 62

def uniquePaths(self, m, n):
    dp=[[0 for _ in range(n)] for _ in range(m)]
    #First row
    for i in range(n):
        dp[0][i]=1
    #First column
    for i in range(m):
        dp[i][0]=1
    #Fill
    for i in range(1,m):
        for j in range(1,n):
            dp[i][j]=dp[i-1][j]+dp[i][j-1]
    return dp[m-1][n-1]