class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        for each_num in nums:
            if each_num in seen:
                return True
            else:
                seen.add(each_num)

        return False            
         