class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        repeats = set()
        for num in nums:
            if num in repeats:
                return num
            repeats.add(num)