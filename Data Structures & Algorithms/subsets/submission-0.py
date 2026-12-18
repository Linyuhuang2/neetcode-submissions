class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # 初始化变量
        cur_subset = []
        output = []

        # 写dfs 递归遍历nums
        def dfs(i):
            # 停止条件： i走到nums尽头
            if i == len(nums):
                output.append(cur_subset.copy())
                return
            # 1) 选nums[i]
            cur_subset.append(nums[i])
            dfs(i + 1) # 继续看下一个数
            # 2) 回退一步，做另一个选择
            cur_subset.pop() # 撤回
            dfs(i + 1) # 不选nums[i], 选了下一个数

        dfs(0) 
        return output

