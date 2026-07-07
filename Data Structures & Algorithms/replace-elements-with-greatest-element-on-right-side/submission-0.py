class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        result = []
        max_sofar = -1
        end = len(arr) - 1

        while end >= 0:
            result.append(max_sofar)
            max_sofar = max(max_sofar, arr[end])
            end -= 1

        result.reverse()
        return result