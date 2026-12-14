class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        """数字用stack存放，用if判断遇到运算符，正常取出数字进行计算
        """

        # 初始化栈
        stack = []

        # 遍历tokens
        for token in tokens:
            if token == "+":
                b = stack.pop()
                a = stack.pop()
                stack.append(a + b)
            elif token == "-":
                b = stack.pop()
                a = stack.pop()
                stack.append(a - b)
            elif token == "*":
                b = stack.pop()
                a = stack.pop()
                stack.append(a * b)
            elif token == "/":
                b = stack.pop()
                a = stack.pop()
                stack.append(int(a / b))
            else:
                stack.append(int(token))
        
        return stack[0]
