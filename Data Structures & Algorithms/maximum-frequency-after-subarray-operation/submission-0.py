class Solution:
    def maxFrequency(self, nums: List[int], k: int) -> int:
        # idea make a sliding window of frequencies, where the maximum frequency of other elements but k sum to any outside total of k and substract any inside total of k
        # for knowing the frequencies, i could do a max heap
        # assuming the "sum" is top frequency + out k - in k, if sum < 0 then slide, and since we dont really care about the max number
        
        cnt = defaultdict(int)
        res = 0
        for num in nums:
            cnt[num] = max(cnt[num], cnt[k]) + 1
            res = max(res, cnt[num] - cnt[k])
        return cnt[k] + res