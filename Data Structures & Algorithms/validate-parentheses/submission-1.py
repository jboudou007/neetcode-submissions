class Solution:
    def isValid(self, s: str) -> bool:
        mapper = {')':'(', ']':'[', '}':'{'}
        stack = []

        for char in s:
            if char not in mapper.keys():
                stack.append(char)
            else:
                if not stack or stack[-1] != mapper[char]:
                    return False
                stack.pop()    

        return len(stack) == 0                        