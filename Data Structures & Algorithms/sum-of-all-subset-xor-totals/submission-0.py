class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        def dfs(index, current_xor):
            if index == len(nums):
                return current_xor

            #two options
                #first we include nums at index
                #second option is that we don't include it    

            include = dfs(index + 1, current_xor ^ nums[index])

            exclude = dfs(index + 1, current_xor)

            return include + exclude   

        return dfs(0, 0)   
        