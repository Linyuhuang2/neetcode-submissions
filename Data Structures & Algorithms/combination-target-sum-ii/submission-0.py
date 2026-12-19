class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        # 初始化变量
        res = []
        candidates.sort() # 对candidates进行排序，相同元素可以相邻

        # 定义dfs函数
        def dfs(start, path, total):
            # 每次递归循环，先判断停止条件
            if total == target:
                res.append(path.copy()) # 满足要求直接copy and append进res
                return
            if total > target:
                return
            
            # 主递归循环
            for i in range(start, len(candidates)):
                # 跳过同一层递归已经用过的相同数值
                if i > start and candidates[i] == candidates[i - 1]:
                    continue
                # 剪枝： 若当前total+candidate 已经大于target
                if total + candidates[i] > target:
                    break # 直接停下
                
                path.append(candidates[i])
                # 递归到下一个 i+1
                dfs(i + 1, path, total + candidates[i])
                path.pop() # 撤销选择 / 回溯，把刚才加入的 candidates[i] 弹出，尝试i+1数字
        
        dfs(0, [], 0)
        return res