class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        def backtrack(index, path, curr_sum):
            if curr_sum == target:
                result.append(path.copy())
                return 

            if curr_sum > target or index == len(nums):
                return     

            path.append(nums[index])
            backtrack(index, path, curr_sum + nums[index])
            path.pop()

            backtrack(index + 1, path, curr_sum)    

        backtrack(0, [], 0)

        return result        