class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = Counter(nums)

        max_heap = []

        for key, val in freq.items():
            max_heap.append((-val, key))

        
        heapq.heapify(max_heap)
        result = []
        while k > 0:
            if max_heap:
                result.append(heapq.heappop(max_heap)[1])
            k -= 1
        return result    

        