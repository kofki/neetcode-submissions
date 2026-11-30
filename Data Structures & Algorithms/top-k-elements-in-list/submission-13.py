class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = Counter(nums)
        nums = sorted(frequency.items(), key=lambda x: -x[1])
        return [key for key, val in nums[:min(k, len(nums))]]