class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        """
        窗口长度为s1的len；
        在s2里划定s1 len长度的窗口，左右指针一起向右平移，
        创建一个窗口的频次变量，比较当前窗口和s1的字符频次是否一致；
        使用26 array记录窗口内字符频次。

        """
        # 边界情况
        if len(s1) > len(s2):
            return False


        # 创建指针，变量
        l = 0
        r = l + len(s1) -1

        

        # 创建s1 count：
        s1_count = [0 for _ in range(26)]
        for ch in s1:
            idx = ord(ch) - ord('a') # 字符映射为数字下标
            s1_count[idx] += 1 
        
        # 创建滑动窗口count
        win_count = [0 for _ in range(26)]
        # update滑动窗口count的初始数值
        for i in range(len(s1)):
            win_count[ord(s2[i]) - ord('a')] += 1
        
        # 开始滑动窗口
        while r < len(s2) - 1:
            #先比较初始窗口：
            if win_count == s1_count:
                return True
            # 若初始窗口不满足条件，开始滑动
            else:
                # 先更新窗口count：
                win_count[ord(s2[l]) - ord('a')] -= 1 # 左指针字符计数-1
                l += 1
                r += 1 # 窗口向右移动1
                win_count[ord(s2[r]) - ord('a')] += 1 # 右指针字符计数+1
        if win_count == s1_count:
            return True
        
        return False
        




            
            