class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        intervals.append(newInterval)
        intervals.sort()
        result = [intervals[0]]
        for current in intervals[1:]:
            prev_interval = result[-1]
            if current[0] <= prev_interval[1]:
                prev_interval[1] = max(prev_interval[1], current[1])
            else:
                result.append(current)     
            

        return result    