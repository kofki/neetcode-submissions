class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)
        res = r
        while l <= r:
            m = (r + l) // 2
            required = 0 
            for pile in piles:
                required += math.ceil(float(pile)/m)
            if required > h:
                l = m + 1
            else:
                r = m -1
                res = m

        return res