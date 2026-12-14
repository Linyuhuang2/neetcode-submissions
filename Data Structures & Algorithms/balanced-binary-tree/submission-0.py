# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        # 新建平衡属性
        self.balanced = True

        # 新建一个高度计算函数
        def get_height(node):
            #设定0高度条件：空节点
            if not node:
                return 0
            #分别看当前node左右分支高度
            l_h = get_height(node.left)
            r_h = get_height(node.right)

            #每次检查当前node的分支是否已经不平衡（高度差超过1）
            if abs(l_h - r_h) > 1:
                self.balanced = False
            
            #当前node的高度汇报给上一层
            return max(l_h, r_h) + 1

        # 从root开始跑高度函数
        get_height(root)
        # 返回平衡属性的状态
        return self.balanced