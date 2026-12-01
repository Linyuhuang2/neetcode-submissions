class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        # 1. 把字符串变为小写
        s = s.lower()

        # 2. 新建两个指针： l r 
        l, r = 0, len(s) - 1 

        # 3. 当l没有到中间时：同步比对
        while l < r:

            # 跳过左侧非字母数字字符
            while l < r and not s[l].isalnum():
                l += 1

            # 跳过右侧非字母数字字符
            while l < r and not s[r].isalnum():
                r -= 1
            
            # 比较两个字符, 如果不同就返回False
            if s[l] != s[r]:
                return False

            # 不满足if，就一直比下去直到不满足l<r
            l += 1
            r -= 1
        
        # 一直比完了的话没有False就需要返回True
        return True 