class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        """ 正数weight先转换成负数，然后放进heap里，这样pop出的就是最大重量的相反数，最小重量
        """
        # weight取负数，最小堆变最大堆
        max_heap = [-s for s in stones] # 建立最大堆
        heapq.heapify(max_heap)

        # 主循环，遍历stones：只要heap里有>1块石头，就继续撞：
        while len(max_heap) > 1:
            # pop的y是绝对值最大的，x是第二
            y = heapq.heappop(max_heap)
            x = heapq.heappop(max_heap)
            # 若x y不相等，差值重量在撞击后放回heap里
            if y != x:
                heapq.heappush(max_heap, y - x)
        
        # 返回最后结果：
        return -max_heap[0] if max_heap else 0 