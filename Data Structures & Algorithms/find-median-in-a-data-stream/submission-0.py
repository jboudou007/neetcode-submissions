"""
We maintain a max_heap (as a min_heap with negated values) for the left half
we also maintain a min_heap for the right half
Then the goal will be to balance both heaps such that
    either both heaps have the same size
    or the max_heap has 1 more element than min_heap (to handle the odd-length case)
"""
import heapq
class MedianFinder:

    def __init__(self):
        self.min_heap = []
        self.max_heap = []
        

    def addNum(self, num: int) -> None:
        heapq.heappush(self.max_heap, -num)

        #ensure that every element in max_heap <= every element in min_heap
        heapq.heappush(self.min_heap, -heapq.heappop(self.max_heap))

        #balance sizes
        if len(self.min_heap) > len(self.max_heap):
            heapq.heappush(self.max_heap, -heapq.heappop(self.min_heap))

        

    def findMedian(self) -> float:
        if len(self.max_heap) > len(self.min_heap):
            return -self.max_heap[0]
        else:
            return (-self.max_heap[0] + self.min_heap[0]) / 2    
        

        


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()
