class Solution:
    def search(self, nums: List[int], target: int) -> int:
        """
        双指针迭代的二分查找：
        维护左右边界 l 和 r，每次通过中点 mid 砍掉一半不可能包含 target 的区间
        """
        # 初始化左右搜索边界
        l = 0
        r = len(nums) - 1 # 当前有效查找区间为闭区间 [l, r]

        # 2. 循环判断区间是否为空
        while l <= r:
            # 3. 取当前区间中间位置，取出中间值和target比较
            mid = l + (r - l) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                l = mid + 1 # 区间左界放到中点+1位置继续搜索
            else:
                r = mid - 1 # 中点数大于target，令右界放到中点-1位置继续搜索
        
        # while结束还没有命中target：
        return -1 