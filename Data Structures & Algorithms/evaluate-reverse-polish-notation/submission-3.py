class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for i in range(len(tokens)):
            if tokens[i] == "+":
                int1 = int(stack.pop())
                stack[-1] += int1
            elif tokens[i] == "-":
                int1 = int(stack.pop())
                stack[-1] -= int1
            elif tokens[i] == "*":
                int1 = int(stack.pop())
                stack[-1] *= int1
            elif tokens[i] == "/":
                int1 = int(stack.pop())
                stack[-1] = int(stack[-1] / int1)
            else : 
                stack.append(int(tokens[i]))

        return stack[0]