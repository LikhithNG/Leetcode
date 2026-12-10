class Solution:
    def firstUniqChar(self, s: str) -> int:
        result={}

        for char in s:
            result[char]=result.get(char,0)+1

        for i,char in enumerate(s):
            if result[char]==1:
                print(i,char)
                return i
        return -1

