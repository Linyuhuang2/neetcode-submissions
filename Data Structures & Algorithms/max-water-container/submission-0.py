class Solution:
    def maxArea(self, heights: List[int]) -> int:
        """
        找一个变量储存历史最大面积，同时两个指针向中间一次移动一个人。
        初始位置就是左右指针在最外侧的两个bar上，计算面积，存入历史最大值。
        然后比较两个bar，左边小于右边，移动左边，试图找到更高的左bar；反之（左边大于等于右边），移
        动右边；每次移动之后重新计算面积，如果面积变大了，更新历史最大面积。一直到两个指针重合

        """

        # 初始化两个指针，最大历史面积变量
        l, r = 0, len(heights) - 1
        ma = 0

        # 开始比较:两个指针没有相遇的时候就一直比较

        while l < r:

            # 先定义一个面积
            a = (r - l) * min(heights[l], heights[r])

            # 如果当前面积大于历史最大面积：
            if a > ma:
                ma = a # 更新历史最大面积

            # 移动两个bar里面较矮的一个：
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        
        # 返回最大面积
        return ma
            
        
