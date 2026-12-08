class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        result1={}
        result2={}
        if len(s)!=len(t):
            return False
        for char in s:
            if char in result1:
                result1[char]+=1
            else:
                result1[char]=1
        for char in t:
            if char in result2:
                result2[char]+=1
            else:
                result2[char]=1
        if result1==result2:
            return True 
        else:
            return False
            
    


        


