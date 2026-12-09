class Solution(object):
    def isAnagram(s, t):
        if len(s)!=len(t):
            return False
        freq={}
        for letter in s:
            if letter in freq:
                freq[letter]+=1
            else:
                freq[letter]=1
        for letter in t:
            if letter not in freq:
                return False
            freq[letter]-=1
        for letter in freq:
            if freq.get(letter)>0:
                return False
        return True

#OR
# IF SORTED(S) == SORTED(T): RETURN TRUE