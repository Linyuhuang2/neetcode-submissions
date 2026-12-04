class Solution:
    def trap(self, height: List[int]) -> int:

        """
        计算积水（面积）。
        在考虑二维面积的同时也要考虑积水的短板效应。
        积水容量（面积）的总和其实就是每个bar可以接水面积的总和。
        bar的正上方可以积水的面积其实取决于左右两侧的最低bar。这个面积其实就是1 * 当前bar和最低bar的高度差
        """
        # edge case
        if not height:
            return 0

        # 新建左右两个指针，左右历史最高bar高度，ans = 总面积
        l, r = 0, len(height) - 1
        lm, rm = 0, 0
        ans = 0

        # 开始让左右两个指针遍历所有bar：
        while l < r:
            if height[l] < height[r]:
                # 左边更矮，先更新/看 lm，再算 l 这一列的积水，然后 l += 1
                lm = max(lm, height[l])
                ans += lm - height[l]
                l += 1

            else:
                # 右边更矮或相等，先更新/看 rm，再算 r 这一列的积水，然后 r -= 1
                rm = max(rm, height[r])
                ans += rm - height[r]
                r -= 1

        return ans