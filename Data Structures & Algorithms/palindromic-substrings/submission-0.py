class Solution:
    def countSubstrings(self, s: str) -> int:
        # 初始化变量
        n = len(s)
        res = 0

        
        # 定义搜索函数：中心扩展（双指针）
        def expand(l, r):
            nonlocal res
            while l >= 0 and r < n and s[l] == s[r]: 
                l -= 1 # 左指针向左移动
                r += 1 # 右指针向右移动
                res += 1
                

        
        # 开始遍历s
        for i in range(n):
            # 寻找奇数长度回文子串：
            expand(i, i)
            # 寻找偶数长度回文子串：
            expand(i, i + 1)
        
        return res
        
        
        