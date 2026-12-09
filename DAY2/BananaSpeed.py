class Solution(object):
    def minEatingSpeed(self, piles, h):
        l=1
        u=max(piles)
        while l<=u:
            mid=l+(u-l)//2
            hours=0
            for b in piles:
                hours+=(b+mid-1)//mid

            if hours<=h:
                u=mid-1
            else:
                l=mid+1
        return l