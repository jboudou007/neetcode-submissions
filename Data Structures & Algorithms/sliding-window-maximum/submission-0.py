class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        queue = deque()
        result = []
        counter = 0

        for i, num in enumerate(nums):

            #maintain decreasing order in deque
            while queue and nums[queue[-1]] < num:
                queue.pop()
            
            queue.append(i)

            #remove indices outside the window
            if queue[0] <= i - k:
                queue.popleft()

            #record result once window is full
            if i >= k - 1:
                result.append(nums[queue[0]])     

        return result
        