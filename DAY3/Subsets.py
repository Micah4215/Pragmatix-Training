#LC 78 Usig backtracking
class Sub:
    def subsets(self,nums):
        result=[]
        self.ops(0,nums,[],result)
        return result
    def ops(self,index,nums,curr,result):
        result.append(curr.copy())
        for i in range(index,len(nums)):
            #Choose
            curr.append(nums[i])
            #Explore
            self.ops(i+1,nums,curr,result)
            #Unchoose
            curr.pop()

nums=[1,2,3]
print(Sub().subsets(nums))