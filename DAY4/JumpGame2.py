class Solution(object):
    def jump(self, nums):
        if len(nums)<0:
            return 0
        jumps=0
        currReach=0
        maxReach=0
        for i in range(len(nums)-1):
            maxReach=max(maxReach,i+nums[i])
            if i==currReach:
                jumps+=1
                currReach=maxReach
        return jumps