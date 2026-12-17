class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        """
        走到任意一格 (r, c)（第 r 行、第 c 列），上一步只能来自：
上方格子 (r - 1, c)（往下走一步到这）
左方格子 (r, c - 1)（往右走一步到这）
dp[r][c] = dp[r - 1][c] + dp[r][c - 1]
        """
        # 定义缓存和变量
        # 走到地图上 (r, c) 这一格，一共有多少条不同的路线
        dp = [[1] * n for _ in range(m)] # m×n 
        # 开始遍历
        for r in range(1, m):
            for c in range(1, n):
                dp[r][c] = dp[r - 1][c] + dp[r][c - 1]
        # 右下角是终点
        return dp[m - 1][n - 1]
