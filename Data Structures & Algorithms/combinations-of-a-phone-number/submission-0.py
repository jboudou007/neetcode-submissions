class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []

        letter_map = {'2':'abc',
                      '3':'def',
                      '4':'ghi',
                      '5':'jkl',
                      '6':'mno',
                      '7':'pqrs',
                      '8':'tuv',
                      '9':'wxyz'}

        def combine(index):
            if index == len(digits):
                return [""]

            #get combination for the rest of the string
            rest = combine(index + 1)
            chars = letter_map[digits[index]]
            result = []

            for char in chars:
                for suffix in rest:
                    result.append(char + suffix)

            return result

        return combine(0)                              

        