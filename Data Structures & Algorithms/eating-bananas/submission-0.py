class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        """ 找到k的上界和下界，在其中搜索满足要求的最小k
        """
        # 新建变量和搜索边界
        l = 1 # k的下界（左），最慢k
        r = max(piles) # k的上界（右），piles中最大元素,最快k

        # 在k的上下界内开始用二分法搜索
        ans = r # 初始化ans为最大合法答案
        while l <= r:
            mid = l + (r - l) // 2
            hours = 0
            for p in piles:
                hours += (p + mid - 1) // mid
            if hours <= h:
                ans = mid # 更新ans为当前mid
                r = mid - 1 # 向左移动上界
            else:
                l = mid + 1
        
        return ans
                
        