class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        n, m = len(grid), len(grid[0])
        directions = [(0, 1), (0, -1), (-1, 0), (1, 0)]
        def dfs(r, c):
            q = deque()
            q.append((r, c))
            grid[r][c] = "0"
            while q:
                row, col = q.popleft()
                for dr, dc in directions:
                    dx, dy = dr+row, dc+col
                    if not (0 <= dx < n and 0 <= dy < m) or grid[dx][dy] == "0":
                        continue
                    grid[dx][dy] = "0"
                    q.append((dx, dy))
        islands = 0
        for i in range(n):
            for j in range(m):
                if grid[i][j] == "1":
                    dfs(i, j)
                    islands += 1
        return islands
