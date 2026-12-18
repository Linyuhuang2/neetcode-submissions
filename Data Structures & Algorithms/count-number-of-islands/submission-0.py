class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # 初始化变量
        rows, cols = len(grid), len(grid[0]) 
        islands = 0 

        # 定义dfs函数
        def dfs(r: int, c: int) -> None:
            # 1. 边界条件：越界，遇到水，已访问过
            if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == "0":
                return 
            # 2. 标记当前陆地为0 代表已经来过，避免重走
            grid[r][c] = "0"
            # 3. 向当前格子的4个方向递归扩散：
            dfs(r + 1, c) 
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)
        
        # 调用dfs函数，对grid进行遍历：
        for r in range(rows):
            for c in range(cols):
                # 若遇到陆地, 先把这个陆地加入到岛屿list，然后对该岛屿的4个边向外探索
                if grid[r][c] == "1": 
                    islands += 1
                    dfs(r, c)
        return islands
