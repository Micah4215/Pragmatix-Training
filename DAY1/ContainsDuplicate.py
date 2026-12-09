#LC 217

class Solution:
    def containsDuplicate(self, nums):
        n=len(nums)
        map={}
        for i in range(n):
            if nums[i] in map:
                map[nums[i]]+=1
                return True
            else:
                map[nums[i]]=1
        return False