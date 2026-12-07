class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        """
        找到一个出现最频繁的字母，把它附近（窗口内）的其他字母换成它
        只要窗口<=k，就可以完全替换；
        反之，就需要缩小窗口

        用dict处理滑动窗口内的字母及其频次，用滑动窗口负责最大子串

        先建立一个空dict记录窗口内频次，然后新见到的字母先和dict的key对比，没有的话把字母/频次作为键值对放进dict，随着滑动窗口的变动update；
        动态滑动窗口：当需要替换的字母数>k时，缩减窗口size，左指针右移
        左指针 = 0； 右 = 0 。 循环的主体是r，l随着条件右移
        需要替换次数 = 窗口长度（r - l +1）-相同字母频次


        """

        # 定义变量
        l, r = 0, 0 # 指针
        count = {} # 频次字典
        max_freq = 0 # 最大频次
        res = 0 # 解：最大子串的len

        # 在子串内的滑动窗口：
        while r < len(s):
            # 记录并更新频次
            if s[r] in count.keys():
                count[s[r]] += 1
            else:
                count[s[r]] = 1
            # 处理窗口大小：
            max_freq = max(count.values())
            # 替换次数 > k , 右移l, 从字典中移除多余的左指针字符计数
            while r - l + 1 - max_freq > k:
                count[s[l]] -= 1
                l += 1
            
        
            # 最大子串 = 最后的窗口长度
            res = max(res, r - l + 1)

             # 所有判断结束后，r向右移动
            r += 1
        
        return res

            