#Longest window(subarray) where difference btw max and min of the window<=k
#Sliding window with variable size 2 pointer method

ls=[1,3,5,7,9]
k=4
l=0
maxLength=0
for right in range(len(ls)):
    if ls[right]-ls[l]>k:
        l+=1
    maxLength=max(maxLength, right-l+1)
print(maxLength)