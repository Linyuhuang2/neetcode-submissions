class Solution:
    def rob(self, nums: List[int]) -> int:
        """
        dp[i] = max(dp[i - 1], dp[i - 2] + nums[i])
        """
        # 初始化缓存变量
        memo = {} # key: index; value: 从i到末尾能偷的最大金额

        # 定义dfs函数
        def dfs(i):
            # 处理边界条件
            if i >= len(nums):
                return 0
            if i in memo:
                return memo[i]

            # 两种选择：偷当前这家和不偷
            rob_current = nums[i] +dfs(i + 2)        
            skip_current = dfs(i + 1)

            memo[i] = max(rob_current, skip_current) # 选择max的一个option放进memo
            return memo[i]

        return dfs(0)

