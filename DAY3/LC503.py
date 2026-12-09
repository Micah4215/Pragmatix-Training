#Next Greater Element II (circular list is used)

class Solution:
    def nextGreatII(self,nums):
        n=len(nums)
        stack=[]
        result=[-1]*n
        #Traverse array
        for i in range(2*n):
            curr=nums[i%n]
            #Find next greater
            while stack and nums[stack[-1]]<curr:
                index=stack.pop()
                result[index]=curr
            #Pushing only the first pss indexes
            if i<n:
                stack.append(i)
        return result


nums=[1,2,1]
obj=Solution()
ansStack=obj.nextGreatII