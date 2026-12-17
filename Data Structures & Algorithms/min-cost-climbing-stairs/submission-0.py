class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        """
        # dfs(i) = cost[i] + min(dfs(i + 1), dfs(i + 2))
        """
        # 定义缓存和变量
        n = len(cost)
        cache = [-1] * n

        # 定义dfs函数，搜索成本
        def dfs(i: int) -> int:
            # 边界条件：到达或跨过顶部，无需再花费
            if i >= n:
                return 0
            # 查cache：
            if cache[i] != -1:
                return cache[i]

            # 在位置i 需要cost[i], 然后选择步伐中成本最小的
            cache[i] = cost[i] + min(dfs(i + 1), dfs(i + 2))
            return cache[i]
        # 从index 0 和 1 里面取成本更小的
        return min(dfs(0), dfs(1))