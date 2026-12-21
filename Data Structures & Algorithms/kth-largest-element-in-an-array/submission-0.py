import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # 1. nums乘-1
        nums = [-x for x in nums]

        # 2. nums 堆化
        heapq.heapify(nums)

        # 3. pop k次
        res = 0
        for _ in range(k):
            res = heapq.heappop(nums)
        
        # 4. 取最后1次pop后res的相反数return
        return -res