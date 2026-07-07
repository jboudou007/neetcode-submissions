"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key=lambda Interval: Interval.start)
        min_heap = []

        for each_interval in intervals:
            start_time = each_interval.start
            end_time = each_interval.end

            while min_heap and start_time >= min_heap[0]:
                heapq.heappop(min_heap)

            if min_heap:
                return False

            heapq.heappush(min_heap, end_time)    

        return True              
