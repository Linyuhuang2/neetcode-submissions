class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # 新建一个变量储存最大len 
        # 将array变成set
        num_set = set(nums)
        longest = 0 # 预设=0

        # 开始遍历nums：
        for num in num_set:
            # 先判断num - 1 是否存在：
            if (num - 1) not in num_set:
                curr = num # curr代表当前的consecutive sequence
                length = 1 # 当前consecutive sequence的长度，起始就是1

                # 判断 num+1 是不是存在,探索最长consecutive sequence
                while (curr + 1) in num_set:
                    curr += 1
                    length += 1 # 当前consecutive sequence和长度都要 += 1
                
                # length和longest 比大小，取大赋值longest
                longest = max(longest, length)

        return longest
