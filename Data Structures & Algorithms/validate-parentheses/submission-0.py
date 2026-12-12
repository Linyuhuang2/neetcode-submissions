class Solution:
    def isValid(self, s: str) -> bool:
        """ 用栈判断括号是否符合题目要求
        """

        # 新建空栈 以及 配对字典
        stack = []
        pairs = {
            ")": "(",
            "]": "[",
            "}": "{"
        }

        # 开始遍历括号string
        for char in s:
            if char in pairs:
                # 右括号：若不在栈里，或栈顶不是对应左括号
                if not stack or stack[-1] != pairs[char]:
                    return False
                stack.pop() # 移除有对象的栈中左括号
            else:
                # 左括号：放入栈中，等到后续对应右括号来闭合
                stack.append(char)

        # 遍历string结束后，栈必须为空
        return len(stack) == 0
                