class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-stone for stone in stones]
        heapq.heapify(stones)
        remaining = 0
        print(stones)
        while len(stones) > 1:
            y = heapq.heappop(stones)
            x = heapq.heappop(stones)
            print(stones)
            if y != x:
                heapq.heappush(stones, y-x)
        return -stones[0] if stones else 0