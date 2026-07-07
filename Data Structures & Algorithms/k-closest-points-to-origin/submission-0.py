import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        #step 1: use a hashmap to store the distance of each_point
        min_heap = []
        for each_point in points:
            distance = each_point[0] * each_point[0] +  each_point[1] * each_point[1]
            min_heap.append((distance, each_point))
             
        heapq.heapify(min_heap)

        #step3: append the k closest points to the result
        result = []
        for _ in range(k):
            result.append(heapq.heappop(min_heap)[1])

        return result        

        