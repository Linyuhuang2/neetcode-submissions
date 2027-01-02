class Solution:
    def longestPalindrome(self, s: str) -> str:
        # 初始化变量
        n = len(s)
        res_start = 0
        res_len = 0

        # 定义搜索函数：中心扩展（双指针）
        def expand(l, r):
            nonlocal res_start, res_len
            while l >= 0 and r < n and s[l] == s[r]: 
                l -= 1 # 左指针向左移动
                r += 1 # 右指针向右移动
            curr_len = r - l - 1
            if curr_len > res_len:
                res_len = curr_len # 更新解长度
                res_start = l + 1 # 更新解子串的起始index
        
        # 开始遍历s
        for i in range(n):
            # 寻找奇数长度回文子串：
            expand(i, i)
            # 寻找偶数长度回文子串：
            expand(i, i + 1)
        
        return s[res_start:res_start + res_len]