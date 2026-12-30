class Solution:
    def rob(self, nums: List[int]) -> int:
        """
        dp[i] = max(dp[i - 1], dp[i - 2] + nums[i])
        环形房子收尾相连，拆成两个线性排列，一个有首没尾，一个有尾没首
        """
        

        # 处理边界条件
        if len(nums) == 1:
            return nums[0] # 直接返回这个数
        
        # 定义线性robber函数, arr代表input list排列的房子
        def rob_linear(arr):
            # 初始化缓存变量
            memo = {} # key: index; value: 从i到末尾能偷的最大金额

            # 定义dfs函数
            def dfs(i):
                # 处理边界条件
                if i >= len(arr):
                    return 0
                if i in memo:
                    return memo[i]

                # 两种选择：偷当前这家和不偷
                rob_current = arr[i] + dfs(i + 2)        
                skip_current = dfs(i + 1)

                memo[i] = max(rob_current, skip_current) # 选择max的一个option放进memo
                return memo[i]

            return dfs(0)

        # 把两个线性排列的房子作为input(左闭右开)， call robber函数：
        return max(rob_linear(nums[:-1]), rob_linear(nums[1:]))

        