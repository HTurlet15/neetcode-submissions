class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        sums = 0
        for op in operations :
            if op == '+':
                sums += stack[-1] + stack[-2]
                stack.append(stack[-1] + stack[-2])
            elif op == 'C':
                sums -= stack[-1]
                stack.pop()
            elif op == 'D':
                sums += stack[-1] * 2
                stack.append(stack[-1] * 2)
            else :
                sums += int(op)
                stack.append(int(op))
        return int(sums)