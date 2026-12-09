#LC 704

class Solution(object):
    def search(self, nums, target):
        low=0
        upper=len(nums)-1
        while low<=upper:
            mid=low+(upper-low)//2
            if nums[mid]==target:
                return mid
            elif target<nums[mid]:
                upper=mid-1
            else:
                low=mid+1
        return -1