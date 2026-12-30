class Solution:
    def solve(self, board: List[List[str]]) -> None:
        # 初始化相关变量
        rows, cols = len(board), len(board[0])

        # 定义dfs函数遍历boarder上的O
        def dfs(r, c):
            if r < 0 or r >= rows or c < 0 or c >= cols or board[r][c] != "O":
                return
            board[r][c] = "#"
            dfs(r - 1, c) 
            dfs(r + 1, c)
            dfs(r, c - 1)
            dfs(r, c + 1)

        # 在上边和下边call dfs
        for c in range(cols):
            if board[0][c] == "O":
                dfs(0, c)
            if board[rows - 1][c] == "O":
                dfs(rows - 1, c)
        # 在左边和右边call dfs
        for r in range(rows):
            if board[r][0] == "O":
                dfs(r, 0)
            if board[r][cols -1] == "O":
                dfs(r, cols - 1)
        # 收尾：遍历matrix，剩下的0属于region 可以改成x，#最后改回0
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O":
                    board[r][c] = "X"
                elif board[r][c] == "#":
                    board[r][c] = "O"

