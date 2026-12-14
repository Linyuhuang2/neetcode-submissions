# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # 新建变量
        self.max_dia = 0

        # 新建len函数: 求当前node的最大单边深度
        def length(node):
            if not node:
                return 0

            # 分别用递归计算左右分支len
            l = length(node.left)
            r = length(node.right)
            # 当前节点/子树的最大直径（经过当前node的倒V）
            self.max_dia = max(self.max_dia, r + l)
            # 向上汇报：只能选较长的那条腿继续往上连，加上当前连向父节点的 1 条边
            return max(l, r) + 1
        
        # 对root节点使用len函数求单边深度
        length(root)
        return self.max_dia
        
