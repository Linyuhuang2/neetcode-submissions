from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # 初始化相关变量
        m, n = len(grid), len(grid[0])
        q = deque()
        minute = 0
        fresh = 0

        # 找到烂水果2，放进q
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 2:
                    q.append((r, c))
                elif grid[r][c] == 1:
                    fresh += 1

        # 基于烂水果进行bfs遍历：
        dirs = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        while q and fresh > 0:
            level_size = len(q) # 记录这一分钟要向外传染的一批
            for _ in range(level_size):
                r, c = q.popleft()
                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                    # 3. 先检查不越界，再检查是不是好水果(grid[nr][nc] == 1)
                    if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        fresh -= 1
                        q.append((nr, nc))
            # 这一批传染完了才算过了一分钟
            minute += 1
        
        # 如果没有剩下的好水果，返回minute； 否则返回-1
        return minute if fresh == 0 else -1

            
        