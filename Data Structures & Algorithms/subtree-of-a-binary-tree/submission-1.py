# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        """ 把 root 里的每一个节点都当成一棵新树的根节点，去和 subRoot 调用一次 isSameTree
        """
        # 如果subroot为空：
        if not subRoot:
            return True
        # 若root为空：
        if not root:
            return False
        # 1. 判断当前node是否匹配
        if self.isSameTree(root, subRoot):
            return True
        # 2. 若不匹配，继续寻找root左右子树：
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)

    # 开始定义同一棵树函数
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not p and not q:
            return True
        if not p or not q or p.val != q.val:
            return False
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
            