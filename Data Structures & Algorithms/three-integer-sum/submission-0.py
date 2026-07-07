class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        nums.sort()
        result = []
        seen = set()

        for i in range(n):
            low = i + 1
            high = n - 1

            while low < high:
                summ = nums[i] + nums[low] + nums[high]
                
                if summ == 0:
                    triplet = (nums[i], nums[low], nums[high])
                    if triplet not in seen:
                        result.append([nums[i], nums[low], nums[high]])
                        seen.add(triplet)


                    low += 1
                    high -= 1
                elif summ < 0:
                    low += 1
                else:
                    high -= 1

        return result                    

        