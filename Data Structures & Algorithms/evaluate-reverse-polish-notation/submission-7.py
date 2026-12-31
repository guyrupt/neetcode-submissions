class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        num_stack = []
        # print(help(math))
        for t in tokens:
            if t in '+-*/':
                n2, n1 = num_stack.pop(), num_stack.pop()
                
                if t == '+':
                    num_stack.append(n1 + n2)
                elif t == '-':
                    num_stack.append(n1 - n2)
                elif t == '*':
                    num_stack.append(n1 * n2)
                elif t == '/':
                    temp = n1 / n2
                    if temp > 0:
                        temp = math.floor(temp)
                    else:
                        temp = math.ceil(temp)
                    num_stack.append(temp)
                # print(n1, t, n2, '=', num_stack[-1])
            else:
                num_stack.append(int(t))
        print(num_stack)
        return num_stack.pop()
        