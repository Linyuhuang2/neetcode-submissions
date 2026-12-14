# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        """ 从底部开始先交换nodes，然后交换他们的root（也就是上一级的nodes）。
        这样递归地解题
        """

        # 停止递归的条件：
        if not root:
            return None
        
        # 在当前层，分别翻转子树（对树做操作，递归函数本身）
        self.invertTree(root.left)
        self.invertTree(root.right)
        # 在当前层，调换root的左右分支（箭头）（对分支进行操作）
        root.left, root.right = root.right, root.left

        return root