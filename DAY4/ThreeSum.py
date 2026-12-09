
#Brute force. Time complexity= 0(n^3) and space=0(k)
#class Solution:
#    def threeSum(self,nums):
#        result=set()
#        for i in range(len(nums)):
#            for j in range(i+1,len(nums)):
#                for k in range(j+1,len(nums)):
#                    if nums[i]+nums[j]+nums[k]==0:
#                        vars=tuple(sorted([nums[i],nums[j],nums[k]]))
#                        result.add(vars)
#        return [list(t) for t in result]

#print(Solution().threeSum([-1,0,1,2,-1,-4]))

#OPTIMAL SOLUTION
def threeSum(nums):
    nums.sort()
    n=len(nums)
    result=[]
    for i in range(n-2):
        #Skp duplicates
        if i>0 and nums[i]==nums[i-1]:
            continue
        left=i+1
        right=n-1

        while left<right:
            totalSum=nums[i]+nums[left]+nums[right]
            if totalSum==0:
                result.append([nums[i],nums[left],nums[right]])
                left+=1
                right-=1
                #Skip left duplicate
                while left<right and nums[left]==nums[left-1]:
                    left+=1
                #skip right dplicate
                while left<right and nums[right]==nums[right+1]:
                    right-=1
            elif totalSum<0:
                left+=1
            else:
                right-=1
    return result
            
print(threeSum([-1,0,1,2,-1,-4]))