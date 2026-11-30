class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = set()
        for i, num in enumerate(nums):
            if num > 0:
                break
            l = i+1
            r = len(nums) -1
            while l < r:
                if num + nums[l] + nums[r] < 0:
                    l += 1
                elif num + nums[l] + nums[r] > 0:
                    r -= 1
                else:
                    res.add((num, nums[l], nums[r]))
                    l += 1
                    r -= 1
        return list(res)
        
