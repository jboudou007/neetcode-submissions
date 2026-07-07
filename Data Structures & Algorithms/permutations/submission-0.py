class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        result = []

        used = [False] * n

        def backtrack(path):
            if len(path) == n:
                result.append(path[:])
                return

            for j in range(n):
                if used[j]:
                    continue

                used[j] = True
                path.append(nums[j])
                backtrack(path)
                path.pop()
                used[j] = False

        backtrack([])
        return result            

        