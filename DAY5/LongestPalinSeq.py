#LC 516
def longestPalindromeSubseq(s):
    rev=s[::-1] #reversing string
    n=len(s)
    dp=[[0]*(n+1) for _ in range(n+1)]

    #LCS DP
    for i in range(1,n+1):
        for j in range(1,n+1):
            if s[i-1]==rev[j-1]:
                dp[i][j]=1+dp[i-1][j-1]
            else:
                dp[i][j]=max(dp[i-1][j],dp[i][j-1]) #max(top,left)
    return dp[n][n]