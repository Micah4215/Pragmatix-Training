class Solution(object):
    def checkInclusion(self, s1, s2):
        n1=len(s1) #window size (fixed)
        n2=len(s2)
        if n1>n2:
            return False
        
        s1count=[0]*26 #26 zeros are stored
        windowCount=[0]*26

        for i in range(n1):
            s1count[ord(s1[i])-ord('a')]+=1  #ord- ordinary function;  this lin, we r subtraction x-'a' to get a value (eg:a-a=0 etc)
            windowCount[ord(s2[i])-ord('a')]+=1
        #Checking 1st window
        if s1count==windowCount:
            return True
        #Slide the window
        for right in range(n1,n2):
            windowCount[ord(s2[right])-ord('a')]+=1
            left=right-n1 #as right increaes, lft also increases
            windowCount[ord(s2[left])-ord('a')]-=1 #add right, remove left
            if s1count==windowCount:
                return True
        return False
        
        
