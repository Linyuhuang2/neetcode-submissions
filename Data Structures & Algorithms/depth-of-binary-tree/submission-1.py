# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        """# 当前树的最大深度 = max(左子树深度, 右子树深度) + 1
            # +1 是把当前这个节点自己算进去
        """

        # 1. 先写终止条件：空节点深度为0
        if not root:
            return 0

        # 2. 分别求左右子树的最大深度
        l_dp = self.maxDepth(root.left)
        r_dp = self.maxDepth(root.right)

        # 3. 取左右子树最大值+ 1 node 
        return max(l_dp, r_dp) + 1