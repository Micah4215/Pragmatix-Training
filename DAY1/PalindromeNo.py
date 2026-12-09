class Solution:
    def isPalin(self,x):
        if x<0:
            return False #negative number cannot be palindrome
        reverse= 0
        temp=x
        while x>0:
            lastDigit= x%10
            reverse=reverse*10+lastDigit
            x=x//10

        if(temp==reverse):
            return True
        else:
            return False