class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        # 初始化变量
        rows, cols = len(board), len(board[0]) # 定义board的行数和列数
        path = set() # 记录当前path已访问的格子

        # 定义dfs搜索函数
        def dfs(r, c, i):
            # 全部匹配成功
            if i == len(word):
                return True
            # False条件：越界、字符不匹配、当前格子已经在路径中
            if (r < 0 or c < 0 or r >= rows or c >= cols 
            or board[r][c] != word[i] or (r, c) in path):
                return False
            
            # 1. 做出选择：标记当前格子为已访问
            path.add((r, c))
            # 2. 在已选中格子的四个邻边探索下一个字符：
            res = (
                dfs(r + 1, c, i + 1) or
                dfs(r - 1, c, i + 1) or
                dfs(r, c + 1, i + 1) or
                dfs(r, c - 1, i + 1)
            )
            # 3. 回溯： 撤销标记
            path.remove((r, c))
            return res
        
        # 主循环：遍历board进行搜索
        for r in range(rows):
            for c in range(cols):
                if dfs(r, c, 0):
                    return True
        return False