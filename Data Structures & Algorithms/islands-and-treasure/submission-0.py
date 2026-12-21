from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        # 初始化设定和变量
        m, n = len(grid), len(grid[0])
        q = deque() 

        # 1. 找到所有0，放进q
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 0:
                    q.append((r, c))
        
        # 2. 从0开始，一圈一圈往外扩搜寻INF
        dirs = [(1, 0), (0, 1), (-1, 0), (0, -1)] # 每次遍历一圈4个方向
        while q:
            r, c = q.popleft() # 从左侧开始
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                # 找到陆地：
                if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 2147483647:
                    grid[nr][nc] = grid[r][c] + 1 # 从0开始每次+1
                    q.append((nr, nc)) # 找到陆地后，作为新的起点，再找一圈inf



