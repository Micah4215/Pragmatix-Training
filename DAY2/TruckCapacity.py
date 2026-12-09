#LC 1011
class Solution(object):
    def shipWithinDays(self, weights, days):
        low=max(weights)
        high=sum(weights)

        while(low<high):
            mid=(high+low)//2
            cw=0 #current weight
            rd=1 #required days
            for w in weights: 
                if cw+w>mid: # when sum of w and accumulated weight(cw) > capacity of truck(mid)
                    rd+=1    # we need 1 more day to ship the rest
                    cw=0
                cw+=w
            if rd<=days:
                high=mid
            else:
                low=mid+1
        return low
    
