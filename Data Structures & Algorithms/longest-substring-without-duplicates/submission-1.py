class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        """
        需要一个变量记录最大子串len ，还需要两个指针l和r
        循环条件是r没有到末尾（r<len(string）, 循环主体是r指针。满足特定条件的话移动l指针到r的位置重新开始划定目标子串。
        r从l的位置一直向右，每一次都和l以及最大子串对比。如果新r在窗口里，移动l，重新开始计算并更新最大子串。直到跑完整个loop，输出最大子串的len
        """
        l, r = 0, 0
        maxl = 0
        window = set() # 新建window set作为窗口内字符收集变量

        # 开始loop
        while r < len(s):
            # 比较s[r]和窗口内字符
            while s[r] in window:
                window.remove(s[l])
                l += 1

            # 维护maxl，把新的r放进窗口
            window.add(s[r])
            maxl = max(maxl, r - l +1)
            r += 1




        # 最后输出结果
        return maxl

