class Solution:
    def climbStairs(self, n: int) -> int:
        """ 已经走过的步数进行缓存
        f(k) = f(k-1) + f(k-2)
        """
        # 新建缓存list
        cache = [-1] * n # 长度为 n 的数组，下标 0 ~ n-1 分别存位置 i 的结果，-1 表示未计算
        # 定义dfs函数：搜索走法
        def dfs(k: int) -> int:
            # 定义边界情况：
            if k == n: # input = 台阶数
                return 1
            if k > n:
                return 0 # input > 台阶数
            # 1. 查缓存
            if cache[k] != -1:
                return cache[k]
            # 2. 走1步 + 走2步，然后存入缓存
            cache[k] = dfs(k + 1) + dfs(k + 2)
            return cache[k]
        
        # 返回解
        return dfs(0)

