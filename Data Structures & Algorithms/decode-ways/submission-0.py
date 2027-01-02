class Solution:
    def numDecodings(self, s: str) -> int:
        memo = {} # 记录重复index和他的结果

        # 定义dfs函数递归寻找decode解法：
        def dfs(i):
            # 先列出边界条件：
            # 如果能i走到末尾，说明前面切分都合法，算1种
            if i == len(s):
                return 1
            # 如果i遇到0，不能单独decode，出现死胡同，直接return 0 
            if s[i] == "0":
                return 0
            # 如果当前i已经在memo里，直接返回相应value解法, 避免重复计算
            if i in memo:
                return memo[i]
            
            # 1. 走一步
            ways = dfs(i + 1)
            # 2. 走两步 (10~26才能走两步)
            if i + 1 < len(s) and (
                s[i] == "1" or (s[i] == "2" and s[i + 1] in ("0", "1", "2", "3", "4", "5", "6"))
            ):
                ways += dfs(i + 2)
            memo[i] = ways # 走完当前一回合之后把当前index的decode计算结果写进memo

            return ways

        # call dfs(0)
        return dfs(0)
            