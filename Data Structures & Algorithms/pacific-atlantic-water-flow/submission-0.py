from collections import deque

class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        # 初始化相关变量
        paci = []
        atlan = [] # 两个集合，记录各自能逆流而上的起点
        rows, cols = len(heights), len(heights[0]) # 创建岛屿的长宽
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)] # 创建方向list

        # 定义bfs函数
        def bfs(starts):
            visited = set(starts)
            queue = deque(starts)

            # bfs循环：
            while queue:
                r, c = queue.popleft()
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    # 1. 不越界
                    if not (0 <= nr < rows and 0 <= nc < cols):
                        continue
                    # 2. 没访问过
                    if (nr, nc) in visited:
                        continue
                    # 3. 逆流而上：邻居高度>=当前高度
                    if heights[nr][nc] < heights[r][c]:
                        continue
                    
                    visited.add((nr, nc)) # 访问过的nr nc添加到visited set
                    queue.append((nr, nc)) # nr, nc作为新的起点添加到queue
            return visited # bfs函数return访问过的格子

        # 收集pacific边界(第一行+第一列)
        paci = [(0, c) for c in range(cols)] + [(r, 0) for r in range(rows)]
        # 收集atlantic边界（最后一行+最后一列）
        atlan = [(rows - 1, c) for c in range(cols)] + [(r, cols - 1) for r in range(rows)]
        # call bfss函数，求paci和atlan可以从海边到达的起点：
        paci_reached = bfs(paci)
        atlan_reached = bfs(atlan)
        # 两个结果取交集
        res = []
        for r in range(rows):
            for c in range(cols):
                if (r, c) in paci_reached and (r, c) in atlan_reached:
                    res.append([r, c])
        
        return res