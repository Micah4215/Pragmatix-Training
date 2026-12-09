#LC 34: Find First and Last Position of Element in Sorted Array [OPTIMAL METHOD]
class Solution(object):
    def searchRange(self, nums, target):
        def findFirstIndex():
            start=-1
            low=0
            upper=len(nums)-1
            while low<=upper:
                mid=low+(upper-low)//2
                if nums[mid]==target:
                    start=mid
                    upper=mid-1
                elif target<nums[mid]:
                    upper=mid-1
                else:
                    low=mid+1
            return start
        
        def findLastIndex():
            end=-1
            low=0
            upper=len(nums)-1
            while low<=upper:
                mid=low+(upper-low)//2
                if nums[mid]==target:
                    end=mid
                    low=mid+1
                elif target<nums[mid]:
                    upper=mid-1
                else:
                    low=mid+1
            return end
        return [findFirstIndex(),findLastIndex()]

#BRUTE FORCE APPROACH
#        start=-1
#         end=-1
#         for i in range(len(nums)):
#             if nums[i]==target:
#                 if start==-1:
#                     start=i
#                 end=i
#         return [start,end]