"""
import copy
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        """ dfs:每到一个当前节点，先创建一个值相同的新节点,并立刻把它存进哈希表.
        接着遍历原节点的每一个邻居，递归地去克隆这些邻居，然后把克隆出来的“新邻居”放进 copy.neighbors 里。
        """
        # 准备hash map 和 边界处理
        oldToNew = {} # 存mapping

        # 定义dfs搜索函数
        def dfs(node):
            # 先查当前node是否已经克隆过：
            if node in oldToNew:
                return oldToNew[node]
            # 创建新节点，存入hash map
            copy = Node(node.val) # 用Class创建一个object
            oldToNew[node] = copy
            # 创建一个loop，递归克隆node的所有邻居，并加入新节点copy的邻居列表
            for nei in node.neighbors:
                copy.neighbors.append(dfs(nei)) # append对象是dfs(nei)
            
            return copy
        
        # empty graph (example 3)
        return dfs(node) if node else None