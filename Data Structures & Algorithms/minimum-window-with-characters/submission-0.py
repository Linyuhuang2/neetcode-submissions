class Solution:
    def minWindow(self, s: str, t: str) -> str:
        """
        用两个指针做滑动窗口，窗口size>= len(t)。
        窗口内的t字符的频次要大于等于t的实际频次。
        need: t要求的频次/t的实际字符频次
        window: 窗口中need字符频次
        valid: 窗口中已经满足要求的distinct字符数 

        两个指针从0开始走，右指针一直向右
        window[c] == need[c]时，valid += 1 
        直到满足要求（valid == len(need)）,然后左指针向右收缩到最小子串
        每次左指针右移时，满足valid == len(need)就右移
        右移前，若window[d] == need[d], 移出后更新valid状态，valid -= 1. 窗口收缩结束，下一轮进行扩张

        """

        # 新建变量和指针
        l = 0
        r = 0
        need = []
        window = []
        valid = 0 

        # loop之前初始化最优记录
        best_len = float("inf") # 初始值为无穷大
        start = 0

        # 先建立t的频次list
        need = [0 for _ in range(128)]
        required = 0 # need中一共有的独特字符数
        for ch in t:
            idx = ord(ch)  # 字符映射为数字下标
            if need[idx] == 0:
                required += 1
            need[idx] += 1 
        
        # 创建滑动窗口频次list
        window = [0 for _ in range(128)]
        
        # 滑动窗口：右指针作为loop主体：
        while r < len(s):
            c_idx = ord(s[r]) # 取出s中当前r字符的 index
            r += 1
            # 更新窗口内字符频次
            if need[c_idx] > 0:
                window[c_idx] += 1 # 如果need里已有该字符频次， window同步更新
                if window[c_idx] == need[c_idx]: #每次更新window内字符频次时确认有没有valid
                    valid += 1            
                       
        
        

            # 内层收缩窗口loop：l作为主体
            while valid == required:
                if r - l < best_len: 
                    best_len = r - l 
                    start = l 
                idx = ord(s[l]) # 取出左指针ASCII index
                l += 1
                # 检查该字符是不是t需要的字符，是否需要更新valid
                if need[idx] > 0:
                    if window[idx] == need[idx]: # 意味着去掉这个字符就少了一个valid字符
                        valid -= 1
                    window[idx] -= 1 # 窗口左移，该字符频次更新
            
        return "" if best_len == float("inf") else s[start : start + best_len]

                    


                
            