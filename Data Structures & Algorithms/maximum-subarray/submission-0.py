class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        n = len(nums)
        total_max = nums[0]
        curr_max = nums[0]

        for i in range(1, n):
            curr_max = max(nums[i], curr_max + nums[i])
            total_max = max(total_max, curr_max)

        return total_max    
        