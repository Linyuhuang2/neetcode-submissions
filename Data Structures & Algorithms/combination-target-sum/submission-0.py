class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        # 初始化变量
        res = []
        path = [] # 记录当前正在构造的组合

        # 定义dfs函数
        def dfs(i, remaining):
            # 找到一个有效组合
            if remaining == 0:
                res.append(path.copy())
                return
            # 差额超出或者小于0，剪枝
            if i >= len(nums) or remaining < 0:
                return
        
            # 1) 选nums[i]
            path.append(nums[i])
            dfs(i, remaining - nums[i])
            path.pop() # 回溯
            # 2）跳过nums[i], 看nums[i+1]
            dfs(i + 1, remaining) 
        
        dfs(0, target)
        return res
