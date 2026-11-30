class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #key = numbers (complementary)
        # value = index
        numbers = {}
        for i, number in enumerate(nums):
            if number in numbers:
                return [numbers[number], i]
            numbers[target -number] = i 