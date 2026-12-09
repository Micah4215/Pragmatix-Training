#Brute force method 
#nums_l=len(nums)
#for i in range(nums_l):
#    
#    for j in range(i+1,nums_l):
#        sum=nums[i]+nums[j]
#        if sum==target:
#            res.append(i)
#            res.append(j)
#print(res)

# Optimal soln TC:O(1)

class Solution:
    def twoSum(nums,target):
        seen={}
        n=len(nums)
        for i in range(n):
            diff= target-nums[i]
            if diff in seen:
                return [seen[diff],i]
            seen[nums[i]]=i

nums=[2,7,11,15]
target=9
print(Solution.twoSum(nums,target))