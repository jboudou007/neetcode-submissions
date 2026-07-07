"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key=lambda interval: interval.start)
        min_heap = []

        for each_interval in intervals:
            start_time = each_interval.start
            end_time = each_interval.end

            if min_heap and start_time >= min_heap[0]:
                heapq.heappop(min_heap)

            heapq.heappush(min_heap, end_time)

        return len(min_heap)  
        