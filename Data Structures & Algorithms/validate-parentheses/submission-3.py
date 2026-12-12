class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        CtoO = {')' : '(', 
                '}' : '{', 
                ']' : '['}
        for c in s :
            if len(stack) == 0 and c in CtoO.keys():
                return False
            if c in CtoO.values():
                stack.append(c)
            else:
                if stack[-1] != CtoO[c]:
                    return False
                else :
                    stack.pop()
        return stack == []

                    
                
