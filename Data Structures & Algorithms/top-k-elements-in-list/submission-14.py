class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = Counter(nums)
        total_freq = [[] for _ in range(len(nums) + 1)]
        for ele, freq in frequency.items():
            total_freq[freq].append(ele)
        res = []
        for i in range(len(total_freq)-1, 0, -1):
            for num in total_freq[i]:
                res.append(num)
                if len(res) == k:
                    return res
