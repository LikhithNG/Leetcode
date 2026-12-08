class Solution:
    def containsDuplicate(self, nums1):
        result=set()
        for num in nums1:
            if num in result:
                return True
            result.add(num)
        return False

        