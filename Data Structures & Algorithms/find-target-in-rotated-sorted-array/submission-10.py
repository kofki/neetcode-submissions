class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # when we do the search, we will know that left is sorted if l < mid
        # if number is l < target <mid, then is left
        # if number is target < l and we know that left is sorted, then its in the right
        l, r = 0, len(nums)-1
        while l <= r:
            m = (r +l )//2
            if nums[m] == target:
                return m
            if nums[l] <= nums[m]:
                if target < nums[l] or target > nums[m]:
                    l = m + 1
                else:
                    r = m -1
            else:
                if target > nums[r] or target < nums[m]:
                    r = m -1
                else:
                    l = m + 1
        return -1

                
