class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        # 初始化变量
        res = []
        record = [False for _ in range(len(nums))]

        # 定义dfs函数：全量搜索
        def dfs(path):
            # 停止条件
            if len(path) == len(nums):
                res.append(path.copy())
                return
            
            # 主循环
            for i in range(len(nums)):
                # 先判断当前index是否用过：
                if record[i] is True:
                    continue
                # 确定当前位置的数字
                record[i] = True
                path.append(nums[i])
                # 递归去下一个位置, 弹出上一个数字
                dfs(path)
                path.pop()
                record[i] = False

        dfs([])
        return res