class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        result1={}
        result2={}
        if len(s)!=len(t):
            return False
        for char in s:
            result1[char] = result1.get(char, 0) + 1
        for char in t:
            result2[char] = result2.get(char, 0) + 1
        return result1==result2
            
    


        


