#LC 209

nums=[2,3,1,2,4,3]
target=7
left = 0
minLength = float("inf")
current_sum = 0
        
for right in range(len(nums)):
    current_sum += nums[right]
            
    # Shrink the window from the left while the sum is valid
    while current_sum >= target:
        minLength = min(minLength, right - left + 1)
        current_sum -= nums[left]
        left += 1
print(minLength)