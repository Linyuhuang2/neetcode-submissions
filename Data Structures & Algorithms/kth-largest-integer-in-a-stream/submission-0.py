import heapq
class KthLargest:
    """
    要找“第 k 大”，反而要留住“最大的 k 个数”，并且把这 k 个数里最小的那个放在堆顶（它就是第 k 大）。
    """

    def __init__(self, k: int, nums: List[int]):
        # 写attribute
        self.k = k
        # 初始化堆：h
        self.h = [] # 一个list，储存前k大的数字，同时index 0 就是题目所求的数字
        for x in nums:
            self.add(x)
        

    def add(self, val: int) -> int:
        heapq.heappush(self.h, val)
        if len(self.h) > self.k: # 超过 k 个，就把最小的淘汰掉
            heapq.heappop(self.h)
        return self.h[0]
