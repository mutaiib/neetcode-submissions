class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        duplicate = {}

        for num in nums:
            if duplicate.get(num):
                return num

            duplicate[num] = True
        