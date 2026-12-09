class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        """ 只和第一列比：寻找最后一行满足行首数字<= target的行。target必定在此行。
        """

        # 0. 新建变量和搜索边界（指针）
        m, n = len(matrix), len(matrix[0])
        t, b = 0, m - 1 # m行n列矩阵
        l, r = 0, n - 1
        t_row = -1 # 设定一个初始值代表未命中

        # 1. 先对第一列进行搜索
        while t <= b:
            mid = (t + b) // 2 # 中间数
            if matrix[mid][0] == target:
                return True
            elif matrix[mid][0] < target: 
                t_row = mid # 目标行暂记为mid
                t = mid + 1 # 下移一行上界
            else:
                b = mid - 1 # 上移下界

        # 提前排除： 若前面的while跑完t_row仍然是初始值，
        # 则target<首行首列元素，则target不存在于矩阵
        if t_row == -1:
            return False

        # 2. 对目标行二分搜索：
        while l <= r:
            mid = (l + r) // 2
            if matrix[t_row][mid] == target:
                return True
            elif matrix[t_row][mid] < target:
                l = mid + 1 # 左边界右移到mid+1
            else:
                r = mid - 1
        
        # 最后return False
        return False