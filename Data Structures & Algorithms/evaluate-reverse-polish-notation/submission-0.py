class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = ["+", "-", "*", "/"]

        for token in tokens:
            if token not in operators:
                stack.append(int(token))
            else:
                if stack:
                    a = stack.pop()
                    b = stack.pop()
                    if token == "+":
                        result = int(a) + int(b)
                        stack.append(result)
                    elif token == "-":
                        result = int(b) - int(a)
                        stack.append(result)    
                    elif token == "*":
                        result = int(b) * int(a)
                        stack.append(result)
                    else:
                        result = int(b/a)
                        stack.append(result)            

        return stack[-1]        
        