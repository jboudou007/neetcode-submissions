class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        result = []
        nums.sort()

        def backtrack(index, path):
            if index == n:
                result.append(path.copy())
                return

            path.append(nums[index])
            backtrack(index + 1, path)
            removed_element = path.pop()
            while index + 1 < n and nums[index + 1] == removed_element:
                index += 1

            backtrack(index + 1, path)    

        backtrack(0, [])
        return result    
        