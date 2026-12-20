class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        # 初始化变量
        res = []
        path = []

        def bc(open_count, close_count):
            # 结束条件
            if len(path) == 2 * n:
                res.append("".join(path))
                return
            # 放置左括号：当open的个数< n
            if open_count < n:
                path.append("(")
                bc(open_count + 1, close_count)
                path.pop() # 回溯
            # 放置右括号：当close数量小于open
            if close_count < open_count:
                path.append(")")
                bc(open_count, close_count + 1)
                path.pop() # 回溯
        
        bc(0, 0)
        return res
 
                
                


                
            
            
        

