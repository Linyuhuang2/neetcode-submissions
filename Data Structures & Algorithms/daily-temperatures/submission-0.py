class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        """ 遍历气温，同时维持一个气温降序的index栈。
        当前气温不满足降序时，把栈里的index pop出去，直到栈重新降序。
        然后计算pop出去的index差，按照原来的气温数组的index存入解list。
        """

        # 初始化解列表，栈
        stack = []
        res = [0 for _ in range(len(temperatures))]

        # 遍历气温list
        for i in range(len(temperatures)):
            # 不满足降序时：
            while stack and temperatures[stack[-1]] < temperatures[i]:
                prev_i = stack.pop()
                res[prev_i] = i - prev_i
            
            # 满足降序时：
            stack.append(i)
        
        return res


                