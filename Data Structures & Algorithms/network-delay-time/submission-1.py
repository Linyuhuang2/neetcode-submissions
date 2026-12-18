import heapq

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        """ 有向图+贪心选最短+松弛邻居并判联通
        1. times变成邻接表
        2. 小根堆：每次pop出来的都是耗时最少路径的candidate
        3. 从当前node触发更新邻居的耗时，推入堆里。如果所有node都能到达，len(结果)==n
        """
        # 建立邻接表
        graph = defaultdict(list)
        for u, v, t in times:
            graph[u].append((v, t))

        # 初始化小根堆和最短路径表
        heap = [(0, k)] # (时间，节点)
        shortest = {} # 记录每个节点最短时间

        # 主循环： 
        while heap:
            dist, node = heapq.heappop(heap)
            if node in shortest:
                continue
            shortest[node] = dist 
            
            for nxt, weight in graph[node]:
                if nxt not in shortest:
                    heapq.heappush(heap, (dist + weight, nxt))
        # 判断是否经过n个node
        if len(shortest) != n:
            return -1
        return max(shortest.values())


        