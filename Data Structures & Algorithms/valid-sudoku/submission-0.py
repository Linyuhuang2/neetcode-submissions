class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # 新建三个列表，每个列表放入9个空set
        # 不满足条件直接return False, 满足条件的val放入set内,继续判断下一个坐标
        rows = [set() for _ in range(9)] 
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

        # 对每一raw和column进行遍历：
        for r in range(9):
            for c in range(9):
                # 判断input board的每个坐标（每行每列是否有重复）
                # 新建一个变量储存当前要判断的坐标数字：val
                # board是有两层nest的list：先外后内
                val = board[r][c] 
                # 遇到"."就跳过
                if val == ".":
                    continue

                # 判断每个9宫格：
                # 基于r*w+c 每行3个，一共3行：(row * 3)//3 + (column //3) 
                # 把数独board的坐标压缩到九宫格，得到当前val所在的box index
                box_idx = (r // 3) * 3 + (c // 3)
                # 如果当前val的数字已经出现在三个列表内，说明有重复；
                if val in rows[r] or val in cols[c] or val in boxes[box_idx]:
                    return False
                
                # 如果不满足上述if条件，放入三个list内；
                rows[r].add(val)
                cols[c].add(val)
                boxes[box_idx].add(val)

        return True