class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """
        新建最小买入和最大利润这两个变量。
        左从prices[0]开始走，右从princes[1]开始。
        右指针移动的条件是，当前价格比买入价（左指针）高即可计算利润。
        移动到了比当前l还低的价格上，就可以直接把l跳过去，然后算跳过去之后的l的所有利润
        然后如果当前左指针比之前的最小买入价高，那这一轮都不用看了，直接继续移动左指针。
        """

        # 新建指针，变量
        l, r = 0, 1
        maxp = 0

        # 两个指针开始移动窗口，遍历利润

        while r < len(prices):
            # 满足条件时，计算利润：
            if prices[l] < prices[r]:
                maxp = max(maxp, prices[r] - prices[l])

            else:
                l = r # 令l直接跳到r的位置
            
            r += 1 #移动r 

        return maxp