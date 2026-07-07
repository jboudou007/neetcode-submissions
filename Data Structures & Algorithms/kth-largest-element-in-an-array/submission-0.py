import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        #heappify nums
        #pop the kth element 
        nums = [-each_num for each_num in nums]

        heapq.heapify(nums)

        for _ in range(k):
            kth_largest = -heapq.heappop(nums)

        return kth_largest    

        

        