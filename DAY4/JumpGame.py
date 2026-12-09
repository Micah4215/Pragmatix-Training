class Solution(object):
    def canJump(self, nums):
        maxReach=0
        for i in range(len(nums)):
            if i>maxReach:
                return False
            reach=i+nums[i]
            maxReach=max(maxReach,reach)
            
            if maxReach>=len(nums)-1:
                return True
        return True