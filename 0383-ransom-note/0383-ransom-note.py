class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        result1 = {}
        result2 = {}

        for char in ransomNote:
            result1[char] = result1.get(char, 0) + 1

        for char in magazine:
            result2[char] = result2.get(char, 0) + 1

        for char, count in result1.items():
            if result2.get(char, 0) < count:
                return False

        return True