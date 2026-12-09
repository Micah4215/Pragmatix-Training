# 496. Next Greater Element I
#Monotonic stack with Hash
def nextGreaterElement(self,nums1, nums2):
    stack=[]
    nextGreater={}
    for num in nums2:
        while stack and stack[-1]<num:
            smaller=stack.pop()
            nextGreater[smaller]=num
        stack.append(num)
    while stack:
        nextGreater[stack.pop()]=-1

    result=[]

    for num in nums1:
        result.append(nextGreater[num])
    return result