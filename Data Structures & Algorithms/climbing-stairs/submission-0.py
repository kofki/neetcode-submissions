class Solution:
    def climbStairs(self, n: int) -> int:
        # theory stair[i] = stair[i-1] + stair[i-2]
        # bottom-up, we know that stair[0] = 1, stair[1] = 1
        stairs = [0] * (n+1)
        stairs[0] = 1
        stairs[1] = 1
        for i in range(2, n+1):
            stairs[i] = stairs[i-1] + stairs[i-2]
        return stairs[n]