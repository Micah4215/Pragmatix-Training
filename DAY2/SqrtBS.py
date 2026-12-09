#LC 69 Squareroot of a number using Binary search

class Solution(object):
    def mySqrt(self, x):
        l=0
        u=x
        ans=0
        while l<=u:
            mid=(l+u)//2
            if mid*mid==x:
                return mid
            elif mid*mid<x:
                ans=mid
                l=mid+1
            else:
                u=mid-1
        return ans
