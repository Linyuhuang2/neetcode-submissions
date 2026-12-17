class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        """
        设 dp[i] 表示：以 nums[i] 作为最后一个元素的连续子数组的最大和。
既然必须包含 nums[i]，那么算到 i 的时候，这个子数组只有两种来法：
情况 1：长度是 1。 子数组就只有 nums[i] 自己，和是 nums[i]。
情况 2：长度至少是 2。 因为子数组必须连续，nums[i] 前面紧挨着的一定是 nums[i-1]。所以把 nums[i] 去掉之后，剩下的部分是一个以 nums[i-1] 结尾的子数组：
        """
        # 初始化变量：当前sum，最大sum
        cur_sum = nums[0]
        max_sum = nums[0]

        # 开始遍历nums：
        for x in nums[1:]: # 至少从index 1 开始 
            cur_sum = max(cur_sum + x, x)
            max_sum = max(max_sum, cur_sum)
        
        # 返回解
        return max_sum