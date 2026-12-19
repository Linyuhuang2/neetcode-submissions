class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        # 初始化变量
        nums.sort()
        res = []
        path = []

        # 定义搜索函数
        def bc(start):
            # 开头append path
            res.append(path.copy())
            # 主循环
            for i in range(start, len(nums)):
                # 判断当前数字是否是上一轮用过的statrt数字
                if i > start and nums[i] == nums[i - 1]:
                    continue
                path.append(nums[i])
                bc(i + 1) 
                path.pop()
        
        bc(0)
        return res