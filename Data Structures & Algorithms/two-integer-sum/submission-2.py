class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mapp = {}

        for i in range(len(nums)):
            mapp[nums[i]] = i

        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in mapp and i != mapp[complement]:
                return [i, mapp[complement]]

        return []        

        