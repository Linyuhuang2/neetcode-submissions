class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        """ 距离放进heap里，pop k次
        """
        # 初始化heap
        min_heap = []
        res = []

        # 1.算开根号前的平方和代替距离，避免浮点数；所有点的距离平方和放进heap
        for x, y in points:
            dist = x ** 2 + y ** 2
            min_heap.append([dist, x, y])
        
        # 2. 一次性整理成最小堆
        heapq.heapify(min_heap)

        # 3. 弹出k次，每次拿到当前距离最小的点: while loop
        while k > 0:
            dist, x, y = heapq.heappop(min_heap)
            res.append([x, y])
            k -= 1
        
        return res
