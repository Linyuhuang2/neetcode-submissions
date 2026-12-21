class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        """找到岛屿后统计1的个数。
        """
        # 初始化变量
        rows, cols = len(grid), len(grid[0]) 
        area = [] 

        # 定义dfs函数
        def dfs(r: int, c: int) -> None:
            nonlocal a
            # 1. 边界条件：越界，遇到水，已访问过
            if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == 0:
                return 
            # 2. 标记当前陆地为0 代表已经来过，避免重走
            grid[r][c] = 0
            a += 1 # 计算每个岛屿自己的面积
            # 3. 向当前格子的4个方向递归扩散：
            dfs(r + 1, c) 
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)
        
        # 调用dfs函数，对grid进行遍历：
        a = 0 # 给a一个初始值
        for r in range(rows):
            for c in range(cols):
                # 若遇到陆地, 该岛屿面积开始计算，每遇到一个陆地，a+1，最后该岛屿面积添加到area
                if grid[r][c] == 1: 
                    a = 0 # 新岛屿，重新开始数
                    dfs(r, c)
                    area.append(a)


        return max(area, default=0)