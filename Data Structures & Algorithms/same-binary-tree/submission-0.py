# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        """ DFS 对两棵树同时遍历
        """
        # 先判断p q是否均为空
        if not p and not q:
            return True

        # 2. 一个空，另一个非空
        if not p or not q:
            return False
        
        # 3. 两个节点都非空，但值不一样
        if p.val != q.val:
            return False
        
        # 4. 两节点都非空，值一样，继续对比两节点的左右分支
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
        